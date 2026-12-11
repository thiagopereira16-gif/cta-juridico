# Site e ferramentas de agendamento – Dra. Lays Reis

> Versão oficial e atualizada: repositório `thiagopereira16-gif/site-dra-lays-reis`. Esta pasta é apenas histórico.

Gera, a partir de `config.json`:

| Saída (em `dist/`) | Uso |
|---|---|
| `index.html` | Site de uma página, com botões de WhatsApp em todas as seções e botão flutuante. Aceita `?utm_source=` ou `?origem=` para trocar a mensagem conforme o canal (ex.: `?utm_source=google-ads`). |
| `links/` | Página de links para a bio do Instagram. |
| `agendar/<canal>/` | Links curtos que abrem o WhatsApp direto, com a origem na mensagem: site, instagram, facebook, google, google-ads, meta-ads, impresso, indicacao, recepcao. |
| `qrcodes/` | QR codes (SVG, para gráfica) de panfleto, indicação e recepção. Só são gerados com o número preenchido. |
| `impressos/` | Cartão de visita e panfleto A5 prontos para imprimir ou enviar à gráfica (Ctrl+P, salvar em PDF). |
| `privacidade/` | Política de privacidade (LGPD). |
| `LINKS.md` | Tabela com todos os links por canal. |

## Como usar

1. Preencher `config.json` (WhatsApp, CRM, endereço, horários, convênios, formação). Preencher `rqe_geriatria` somente se houver título de especialista registrado; sem ele, o site não usa a palavra "geriatra".
2. Preencher o responsável pelos dados em `build.py`, função `privacidade()`.
3. Rodar `python3 build.py --producao` (requer `pip install qrcode`). O comando recusa gerar enquanto houver campo pendente.
4. Publicar a pasta `dist/` em hospedagem estática (Netlify, Cloudflare Pages, Hostinger ou similar) e apontar o domínio registrado no Registro.br.
5. Opcional: informar `ga4_id` e `meta_pixel_id` para medição; o carregamento depende do aceite de cookies.

Sem foto da médica, por decisão dela. Se houver autorização para foto no site, substituir o monograma da seção "sobre".
