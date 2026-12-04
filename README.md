# Inventário de Máquina

![CI](https://github.com/FLPROBR/inventario-maquina/actions/workflows/ci.yml/badge.svg)

Coletor de inventário de hardware e software para suporte de TI.

## Funcionalidades
- Coleta hostname, sistema operacional e versão, arquitetura, CPU, RAM, discos e IPs IPv4
- Exportação em JSON (indentado) ou CSV (uma linha por disco)

## Instalação
pip install -r requirements.txt

## Uso
```
python inventario.py --formato json --saida inventario.json
python inventario.py --formato csv --saida inventario.csv
```

## Exemplo de saída
Dados anonimizados (hostname e IP fictícios):
```json
{
  "hostname": "PC-EXEMPLO",
  "sistema": "Windows",
  "versao": "10.0.26200",
  "arquitetura": "AMD64",
  "cpu_modelo": "Intel64 Family 6 Model 85 Stepping 4, GenuineIntel",
  "cpu_nucleos": 8,
  "ram_total_gb": 15.89,
  "discos": [
    {"ponto_montagem": "C:\\", "total_gb": 475.8, "livre_gb": 210.4}
  ],
  "ips": ["192.168.0.10"],
  "coletado_em": "2025-10-10T14:30:00"
}
```

## Testes
pytest -q

## Relação com o curso
Aplica conceitos de suporte técnico e gestão de ativos de TI ao levantar informações de hardware e software.

## Autor
Filipe Ribeiro de Oliveira — [@FLPROBR](https://github.com/FLPROBR)
