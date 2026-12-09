#!/usr/bin/env python3
"""Bounded WSL-only handoff guard; do not start plugins on stale mirrored binds."""
import socket
import time

PORTS = (7818, 8080, 8270, 31099, 31910, 42024)


def probe_ports(ports=PORTS):
    held = []
    try:
        for family, address in ((socket.AF_INET, '0.0.0.0'),
                                (socket.AF_INET6, '::')):
            for port in ports:
                connection = socket.socket(family, socket.SOCK_STREAM)
                held.append(connection)
                connection.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                if family == socket.AF_INET6:
                    connection.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
                connection.bind((address, port))
    finally:
        for connection in held:
            connection.close()


def wait_for_ports(timeout=180, probe=probe_ports, clock=time.monotonic,
                   sleep=time.sleep):
    deadline = clock() + timeout
    while True:
        try:
            probe()
            return
        except OSError as error:
            if clock() >= deadline:
                raise TimeoutError('WSL SageTV ports still unavailable; startup refused') from error
            sleep(min(1, max(0, deadline - clock())))


if __name__ == '__main__':
    wait_for_ports()
    print('WSL IPv4/IPv6 SageTV ports available; native service must remain stopped')
