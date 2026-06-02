import asyncio
import ssl
import socket
import threading
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor

import aiohttp
from tqdm import tqdm

# ── Настройки ──────────────────────────────────────────────
RU_OUTPUT_FILE       = "ru_domains.txt"
NONE_OUTPUT_FILE     = "nocountry.txt"
HTTP_200_OUTPUT_FILE = "pincocfd_200.txt"
LOG_FILE             = "logs.txt"
INPUT_FILE           = "pincocfd.txt"

SITE_TIMEOUT     = 4    # секунд на HTTP-запрос
TLS_TIMEOUT      = 3    # секунд на TLS-рукопожатие
SITE_CONCURRENCY = 100
TLS_WORKERS      = 75
DNS_WORKERS      = 150   # параллельных DNS-резолвов при предфильтре
# ───────────────────────────────────────────────────────────

file_lock = threading.Lock()


def log(message: str):
    with file_lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(message + "\n")


def normalize_domain(entry: str):
    entry = entry.strip()
    if not entry or entry.startswith("#"):
        return None
    if not entry.startswith(("http://", "https://")):
        entry = "https://" + entry
    parsed = urlparse(entry)
    host = parsed.hostname
    if not host or "." not in host:
        return None
    return host


def extract_country(cert: dict):
    subject = cert.get("subject", [])
    for item in subject:
        for key, value in item:
            if key == "countryName":
                return value
    return None


def save_domain(filename: str, domain: str, scheme: str):
    with file_lock:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(f"{scheme}://{domain}\n")


def load_domains_from_file(filename: str) -> list[str]:
    domains = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            domain = normalize_domain(line)
            if domain:
                domains.append(domain)
    return list(dict.fromkeys(domains))


# ── DNS предфильтр ─────────────────────────────────────────
def domain_resolves_sync(domain: str) -> bool:
    """Быстрая синхронная DNS-проверка — не тратим время на мёртвые домены."""
    try:
        socket.getaddrinfo(domain, 443, proto=socket.IPPROTO_TCP)
        return True
    except socket.gaierror:
        return False


async def domain_resolves(domain: str, dns_executor) -> bool:
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(dns_executor, domain_resolves_sync, domain)


# ── TLS ────────────────────────────────────────────────────
def get_tls_country_sync(domain: str):
    context = ssl.create_default_context()
    try:
        with socket.create_connection((domain, 443), timeout=TLS_TIMEOUT) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                country = extract_country(cert)
                return True, country, cert.get("notAfter", "unknown")
    except socket.gaierror as e:
        return False, None, f"DNS error: {e}"
    except (TimeoutError, ssl.SSLError, OSError) as e:
        return False, None, f"TLS/conn error: {e}"
    except Exception as e:
        return False, None, f"Unexpected: {e}"


async def get_tls_country(domain: str, tls_executor):
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(tls_executor, get_tls_country_sync, domain)


# ── HTTP проверка ──────────────────────────────────────────
async def fetch_status(session, url, timeout_seconds):
    timeout = aiohttp.ClientTimeout(total=timeout_seconds)
    try:
        async with session.get(url, timeout=timeout, allow_redirects=True) as resp:
            return resp.status
    except aiohttp.ClientConnectorError:
        return None
    except (aiohttp.ClientError, asyncio.TimeoutError):
        return None
    except Exception:
        return None


async def is_site_alive(session, domain, site_sem):
    async with site_sem:
        for scheme in ("https", "http"):
            url = f"{scheme}://{domain}"
            status = await fetch_status(session, url, SITE_TIMEOUT)
            if status == 200:
                return True, scheme, 200
            if status == 429:
                return True, scheme, 429
    return False, "", None


# ── Основная логика на домен ───────────────────────────────
async def check_domain(domain, session, site_sem, tls_executor, dns_executor):
    # 1) Быстрый DNS-чек — если не резолвится, сразу пропускаем
    resolves = await domain_resolves(domain, dns_executor)
    if not resolves:
        log(f"{domain} | no DNS")
        return

    # 2) HTTP-проверка
    alive, scheme, status_code = await is_site_alive(session, domain, site_sem)
    if not alive:
        log(f"{domain} | dead")
        return

    # 3) Сохраняем живые 200/429
    save_domain(HTTP_200_OUTPUT_FILE, domain, scheme)

    # 4) TLS + страна
    tls_ok, country, tls_info = await get_tls_country(domain, tls_executor)

    if country == "RU":
        save_domain(RU_OUTPUT_FILE, domain, scheme)

    if country is None:
        save_domain(NONE_OUTPUT_FILE, domain, scheme)

    log(f"{domain} | OK | {scheme} | status={status_code} | TLS={tls_ok} | country={country}")


# ── Главный цикл ───────────────────────────────────────────
async def async_main():
    domains = load_domains_from_file(INPUT_FILE)
    print(f"Загружено доменов: {len(domains)}")
    if not domains:
        print("Файл пустой или все строки не прошли normalize_domain — проверь INPUT_FILE")
        return

    for fname in (LOG_FILE, RU_OUTPUT_FILE, NONE_OUTPUT_FILE, HTTP_200_OUTPUT_FILE):
        open(fname, "w").close()

    connector = aiohttp.TCPConnector(ssl=False, limit=SITE_CONCURRENCY)
    site_sem = asyncio.Semaphore(SITE_CONCURRENCY)

    async with aiohttp.ClientSession(connector=connector) as session:
        with ThreadPoolExecutor(max_workers=TLS_WORKERS, thread_name_prefix="tls") as tls_exec:
            with ThreadPoolExecutor(max_workers=DNS_WORKERS, thread_name_prefix="dns") as dns_exec:
                tasks = [
                    check_domain(d, session, site_sem, tls_exec, dns_exec)
                    for d in domains
                ]

                with tqdm(total=len(tasks), desc="Проверка", unit="домен") as pbar:
                    for future in asyncio.as_completed(tasks):
                        await future
                        pbar.update(1)

    print("\nГотово!")
    print("  Живые (200/429): alive200.txt")
    print("  RU-страна:       ru_domains.txt")
    print("  Без страны:      nocountry.txt")
    print("  Лог:             logs.txt")


def main():
    asyncio.run(async_main())


if __name__ == "__main__":
    main()