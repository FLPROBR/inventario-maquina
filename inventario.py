import argparse
import csv
import json
import platform
import socket
from datetime import datetime

import psutil

GB = 1024 ** 3


def _ips():
    ips = []
    for enderecos in psutil.net_if_addrs().values():
        for e in enderecos:
            if e.family == socket.AF_INET and not e.address.startswith("127."):
                ips.append(e.address)
    return ips


def _discos():
    discos = []
    for p in psutil.disk_partitions():
        try:
            uso = psutil.disk_usage(p.mountpoint)
        except OSError:
            continue
        discos.append({"ponto_montagem": p.mountpoint, "total_gb": round(uso.total / GB, 2),
                       "livre_gb": round(uso.free / GB, 2)})
    return discos


def coletar():
    return {
        "hostname": socket.gethostname(),
        "sistema": platform.system(),
        "versao": platform.version(),
        "arquitetura": platform.machine(),
        "cpu_modelo": platform.processor(),
        "cpu_nucleos": psutil.cpu_count(logical=True),
        "ram_total_gb": round(psutil.virtual_memory().total / GB, 2),
        "discos": _discos(),
        "ips": _ips(),
        "coletado_em": datetime.now().isoformat(timespec="seconds"),
    }


def exportar(dados, formato, caminho):
    if formato == "json":
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=2, ensure_ascii=False)
        return
    base = {k: v for k, v in dados.items() if k != "discos"}
    base["ips"] = ";".join(dados["ips"])
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        campos = list(base) + ["ponto_montagem", "total_gb", "livre_gb"]
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for disco in dados["discos"] or [{}]:
            w.writerow({**base, **disco})


def main():
    p = argparse.ArgumentParser(description="Coletor de inventário")
    p.add_argument("--formato", choices=["json", "csv"], default="json")
    p.add_argument("--saida", default="inventario.json")
    a = p.parse_args()
    dados = coletar()
    exportar(dados, a.formato, a.saida)
    print(f"Inventário de {dados['hostname']} salvo em {a.saida}")


if __name__ == "__main__":
    main()
