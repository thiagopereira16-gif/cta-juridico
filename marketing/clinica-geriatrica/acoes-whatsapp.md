# Captação para o WhatsApp profissional da Dra. Lays Reis – kit operacional e ações por canal

Todas as ações abaixo levam o paciente ou o familiar a uma conversa no WhatsApp profissional da médica, com mensagem pronta que identifica o canal de origem ("vim pelo site", "vi o panfleto" etc.). Os links por canal ficam em `site/dist/LINKS.md`, gerado automaticamente.

## 1. Pré-requisito: WhatsApp Business configurado

Usar o aplicativo WhatsApp Business (gratuito), não o WhatsApp comum, em número exclusivo para atendimento.

| Recurso | Configuração |
|---|---|
| Perfil comercial | Nome: "Dra. Lays Reis – Consultório". Categoria: médico/saúde. Endereço, horário, site e e-mail. Foto de perfil: logotipo ou monograma "LR" (sem foto da médica, em coerência com a restrição de imagem). |
| Mensagem de saudação | Ativa para quem escreve pela primeira vez ou após 14 dias sem conversa. |
| Mensagem de ausência | Ativa fora do horário de atendimento. |
| Respostas rápidas | Cadastrar os atalhos do item 2. |
| Etiquetas | Uma por origem e uma por etapa (item 3). |
| Catálogo | Opcional: "Consulta", "Retorno", "Atendimento domiciliar" (se houver), sem preço se a norma ética vedar a divulgação. |

### Textos prontos

Saudação:

> Olá! Aqui é a equipe da Dra. Lays Reis. Obrigado pelo contato. Para agendar, por favor informe o nome do paciente, a idade e o melhor período (manhã ou tarde). Se tiver convênio, informe qual. Em instantes retornamos com os horários.

Ausência:

> Olá! Recebemos sua mensagem fora do horário de atendimento ([PREENCHER: horário]). Retornaremos no próximo horário útil. Em caso de emergência, ligue 192 (SAMU).

## 2. Respostas rápidas (atalhos)

| Atalho | Uso | Texto |
|---|---|---|
| /horarios | Oferecer agenda | Temos os seguintes horários disponíveis: [dia e hora] ou [dia e hora]. Qual fica melhor para vocês? |
| /confirmado | Confirmar | Consulta confirmada para [dia], às [hora], com a Dra. Lays Reis, em [endereço]. Leve documento, carteirinha do convênio (se houver), todos os remédios em uso ou as receitas e exames recentes. O ideal é vir com um acompanhante que conheça a rotina do paciente. |
| /lembrete | Véspera | Passando para lembrar da consulta de amanhã, [dia], às [hora], com a Dra. Lays Reis. Podemos confirmar a presença? |
| /endereco | Localização | Estamos em [endereço]. Link do mapa: [link]. |
| /convenio | Convênios | Atendemos [convênios]. [Se particular: valor e formas de pagamento informados aqui, apenas a quem perguntar.] |
| /clinico | Dúvida médica | Entendemos sua preocupação. Por segurança, orientações médicas são dadas em consulta, quando a Dra. Lays pode avaliar o paciente com calma. Podemos agendar? Se for urgente, procure o pronto-atendimento ou ligue 192. |
| /retorno | Pós-consulta | Olá! Como está [nome do paciente] depois da consulta? A Dra. Lays orientou retorno em [prazo]. Podemos já deixar agendado? |

## 3. Etiquetas e funil

Etiquetas de origem: Site, Instagram, Google, Anúncio Google, Anúncio Meta, Panfleto, Indicação, Recepção. A origem aparece na primeira mensagem do paciente; quem atende aplica a etiqueta imediatamente.

Etiquetas de etapa: Novo contato, Horários enviados, Agendado, Compareceu, Faltou, Retorno.

Regras de atendimento:

1. Primeira resposta em até 15 minutos no horário comercial. Lead de saúde esfria rápido, e o familiar costuma escrever para mais de um consultório.
2. Acompanhamento de quem não agendou: 24 h ("Conseguiu ver os horários?"), 72 h (reoferta de horários) e 7 dias (última mensagem, sem insistência).
3. Lembrete na véspera (/lembrete). Quem faltou recebe reoferta em até 48 h.
4. Pós-consulta: /retorno no prazo indicado pela médica.
5. Planilha semanal simples: origem, data do contato, agendou (s/n), compareceu (s/n). É a métrica que decide onde investir.

LGPD na conversa: pedir só o necessário para agendar; não pedir laudos ou relatos clínicos pelo WhatsApp; mensagens de retorno e de reativação apenas para quem já é paciente ou autorizou o contato; celular de atendimento com bloqueio de tela e backup protegido, pois as conversas contêm dados de saúde.

## 4. Ações por canal

| Canal | Ação | Link a usar | Prioridade |
|---|---|---|---|
| Google Perfil da Empresa | Criar ou reivindicar o perfil do consultório; preencher categoria, horário, fotos do ambiente, site e telefone; cadastrar o link de agendamento no campo próprio (quando disponível) | `/agendar/google/` | 1 |
| Avaliações no Google | Pedir avaliação a todo paciente atendido, pelo WhatsApp, sem oferecer contrapartida; responder a todas | Link de avaliação do perfil | 1 |
| Site | Publicar o site gerado; botão de WhatsApp em todas as seções e flutuante | Automático (origem "site") | 1 |
| Google Ads Pesquisa | Campanha local, anúncio levando ao site com `?utm_source=google-ads`; extensões de chamada e local. Verificar na conta a disponibilidade de recurso de mensagem/WhatsApp no anúncio | `site/?utm_source=google-ads` | 2 |
| Meta Ads (Facebook e Instagram) | Campanha de mensagens com destino WhatsApp, com criativos sem imagem da médica (estrutura, texto, animação). Alternativa: anúncio levando ao site com `?utm_source=meta-ads` | WhatsApp direto ou `site/?utm_source=meta-ads` | 2 |
| Instagram da clínica | Link da bio apontando para a página de links | `/links/` | 2 |
| Indicação de profissionais | Kit com cartões e panfleto com QR code de indicação para médicos de outras especialidades, fisioterapeutas, farmácias e instituições para idosos. Visita presencial, sem qualquer vantagem em troca da indicação | QR `whatsapp-indicacao` | 2 |
| Panfletos e cartões | Distribuição em farmácias, laboratórios, igrejas, grupos de convivência de idosos e associações | QR `whatsapp-impresso` | 3 |
| Recepção | Display de mesa com QR code para retorno e para familiares agendarem | QR `whatsapp-recepcao` | 3 |

Observação ética: o profissional que indica não pode receber pagamento, comissão ou qualquer vantagem pela indicação de pacientes. O kit de indicação é apenas material informativo.

## 5. Medição

- Origem do contato: pela frase automática da primeira mensagem e pela etiqueta.
- Site: cliques no WhatsApp pelo evento `clique_whatsapp` (GA4) e `Contact` (Meta), somente com consentimento de cookies.
- Indicadores mensais: contatos por origem, taxa de agendamento, taxa de comparecimento, custo por agendamento de cada canal pago.
