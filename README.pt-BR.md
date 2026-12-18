# ARA 1766 — Registro de Treino Equestre

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Andamentos, carga semanal e cuidados com o cavalo num registro ao lado da pista.**

## O que faz

Sessões de montaria por andamento, carga semanal e checklist de cuidados — local e privado. Informe os números na interface web ou num arquivo JSON; o núcleo calcula o resumo, uma recomendação e o gráfico — tudo localmente, só biblioteca padrão, zero dependências.

## Demo (determinística, offline)

```text
weekly_min 176 min
load_week 296
care_pct 88%
balance 81
session_min 44 min
walk_share 45%
trot_share 41%
canter_share 14%
recommendation @rec_balanced
```

## Print da interface

![print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1766 demo
./bin/ara1766 log exemplo/sessoes.json
./bin/ara1766 grafico assets/grafico.svg
./bin/ara1766 serve   # http://127.0.0.1:17660
```

A interface é trilíngue (EN/PT/ES) com seletor visível; inglês é o padrão e a escolha fica salva em localStorage.

## API

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue |
| `GET /api/health` | `{"ok":true,"agente":"ara1766","porta":17660}` |
| `GET /api/demo` | Resultado da demo determinística |
| `POST /api/log` | JSON de entrada (veja `exemplo/sessoes.json`) → JSON de resumo |

## Testes

```sh
make check   # testes + diff do gráfico determinístico + demo + exemplo
```

## Privacidade

O servidor escuta só em `127.0.0.1:17660`. Sem rede externa, sem CDN, sem telemetria; seus números nunca saem desta máquina.

## Limites honestos

Os pontos de carga são uma heurística simples de registro, não prescrição veterinária ou de condicionamento. Observe o cavalo, não só os números.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
