import time
import random
import datetime
import packaging
from packaging.version import Version

LOGO = r"""
  ____           _   _   _       _
 |  _ \ ___  ___| | | | | | __ _| |_
 | |_) / _ \/ __| | | |_| |/ _` | __|
 |  _ <  __/ (__| | |  _  | (_| | |_
 |_| \_\___|\___|_| |_| |_|\__,_|\__|

 Trusted Libraries Demo
"""

ENDPOINTS = [
    ("GET", "/api/v1/health", 200, 2),
    ("GET", "/api/v1/packages", 200, 45),
    ("POST", "/api/v1/verify", 200, 120),
    ("GET", "/api/v1/sbom/numpy", 200, 38),
    ("GET", "/api/v1/provenance/flask", 200, 22),
    ("POST", "/api/v1/attest", 201, 340),
    ("GET", "/api/v1/packages/search?q=pandas", 200, 55),
    ("GET", "/api/v1/health/ready", 200, 1),
    ("GET", "/api/v1/signatures/verify", 200, 88),
    ("POST", "/api/v1/scan", 200, 210),
    ("GET", "/api/v1/packages/metadata", 200, 31),
    ("GET", "/api/v1/compliance/slsa", 200, 15),
]

CLIENTS = [
    "10.128.0.12", "10.128.0.34", "10.128.1.7",
    "10.128.2.19", "10.128.0.55", "10.128.3.8",
]

print(LOGO)
print(f"  packaging {packaging.__version__} | Python 3.12 | SLSA Level 3")
print(f"  Base image: registry.access.redhat.com/hi/python:3.12")
print(f"  Source:     packages.redhat.com/trusted-libraries/python")
print()

ts = datetime.datetime.now(datetime.timezone.utc)
for mod in ["config", "crypto.sigstore", "sbom.cyclonedx", "provenance.slsa", "api.routes"]:
    ts += datetime.timedelta(milliseconds=random.randint(20, 80))
    print(f"{ts.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z  INFO  trusted_libs.{mod} — initialized")

ts += datetime.timedelta(milliseconds=random.randint(30, 60))
print(f"{ts.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z  INFO  trusted_libs.server — listening on 0.0.0.0:8080")
print()

for _ in range(6):
    pause = random.uniform(0.8, 3.5)
    time.sleep(pause)
    ts += datetime.timedelta(seconds=pause)
    method, path, status, latency_base = random.choice(ENDPOINTS)
    latency = latency_base + random.randint(-5, 20)
    client = random.choice(CLIENTS)
    print(f"{ts.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3]}Z  INFO  {client} \"{method} {path}\" {status} {max(1, latency)}ms")

while True:
    time.sleep(60)
