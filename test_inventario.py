import csv
import json
from types import SimpleNamespace
from unittest.mock import patch

import inventario


def _coletar_mock():
    particoes = [SimpleNamespace(mountpoint="C:\\"), SimpleNamespace(mountpoint="D:\\")]
    uso = SimpleNamespace(total=500 * inventario.GB, free=200 * inventario.GB)
    enderecos = {"eth0": [SimpleNamespace(family=2, address="192.168.0.10")]}
    with patch("inventario.psutil.disk_partitions", return_value=particoes), \
         patch("inventario.psutil.disk_usage", return_value=uso), \
         patch("inventario.psutil.net_if_addrs", return_value=enderecos), \
         patch("inventario.psutil.cpu_count", return_value=8), \
         patch("inventario.psutil.virtual_memory", return_value=SimpleNamespace(total=16 * inventario.GB)), \
         patch("inventario.platform.system", return_value="Windows"), \
         patch("inventario.platform.version", return_value="10.0"), \
         patch("inventario.platform.machine", return_value="AMD64"), \
         patch("inventario.platform.processor", return_value="CPU Teste"), \
         patch("inventario.socket.gethostname", return_value="pc-teste"):
        return inventario.coletar()


def test_chaves_do_dict():
    d = _coletar_mock()
    for chave in ["hostname", "sistema", "versao", "arquitetura", "cpu_modelo", "cpu_nucleos",
                  "ram_total_gb", "discos", "ips", "coletado_em"]:
        assert chave in d
    assert d["ram_total_gb"] == 16 and len(d["discos"]) == 2


def test_exportar_json(tmp_path):
    saida = tmp_path / "i.json"
    inventario.exportar(_coletar_mock(), "json", saida)
    assert json.loads(saida.read_text(encoding="utf-8"))["hostname"] == "pc-teste"


def test_exportar_csv(tmp_path):
    saida = tmp_path / "i.csv"
    inventario.exportar(_coletar_mock(), "csv", saida)
    linhas = list(csv.DictReader(saida.open(encoding="utf-8")))
    assert len(linhas) == 2 and linhas[0]["hostname"] == "pc-teste" and linhas[1]["ponto_montagem"] == "D:\\"
