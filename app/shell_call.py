from flask import (
    request,
)
import os
import subprocess


def ping_host() -> None:
    address = request.args.get("address")
    cmd = "ping -c 1 %s" % address
    # Noncompliant
    os.popen(cmd)


def resolve_host() -> None:
    host = request.args.get("host")
    cmd = "nslookup %s" % host
    # NOFLUID Controlled variable, non relevant
    os.popen(cmd)


def trace_route() -> None:
    target = request.args.get("target")
    cmd = f"traceroute {target}"
    # Noncompliant; using shell=true is unsafe
    subprocess.Popen(cmd, shell=True)
