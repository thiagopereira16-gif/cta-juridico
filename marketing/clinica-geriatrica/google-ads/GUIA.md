# Campanha no Google Ads – Dra. Lays Reis

Arquivos: `palavras-chave.csv` e `anuncios.csv`, gerados por `gerar_campanha.py`, que também confere os limites de caracteres. Para importá-los, use o Google Ads Editor: Conta > Importar > Do arquivo.

## 1. Pré-requisitos

1. O site precisa estar no ar (GitHub Pages ativado). Sem página de destino funcionando, o Google reprova os anúncios.
2. Criar a conta em ads.google.com com o e-mail do consultório, no **modo especialista** (link "Mudar para o modo especialista" na primeira tela). O modo inteligente cria campanha genérica e gasta mal.
3. Cadastrar o pagamento: cartão ou Pix pré-pago.
4. Vincular o Google Perfil da Empresa, quando criado, para exibir endereço e mapa no anúncio.

## 2. Configuração da campanha

| Item | Configuração |
|---|---|
| Tipo | Pesquisa (Search). Desmarcar "Rede de Display" e "Parceiros de pesquisa" |
| Local | Vitória da Conquista + raio de 30 km. Em opções de local, escolher "Presença: pessoas que estão ou costumam estar nos locais segmentados" |
| Idioma | Português |
| Orçamento inicial | R$ 20 a R$ 30 por dia (cerca de R$ 600 a R$ 900 por mês). É ponto de partida para teste, não garantia de resultado |
| Lances | Primeiras 2 a 3 semanas: "Maximizar cliques", com limite de CPC. Depois de 15 a 20 conversões registradas: "Maximizar conversões" |
| Horário | Todos os dias, das 6h às 22h. Ajustar depois pelo relatório |
| Público | Não usar segmentação por condição de saúde, que é proibida pela política do Google. A campanha é só por palavra-chave |

## 3. Grupos de anúncios

| Grupo | Função | Status |
|---|---|---|
| Marca – nome da médica | Faz o nome dela aparecer em 1º lugar quando pesquisado. Custo baixo, conversão alta | Ativo |
| Médico para idoso | Famílias procurando atendimento para pais e avós | Ativo |
| Temas – memória, quedas e remédios | Busca por problema, ainda sem nome de médico | Ativo |
| Geriatria | Pessoas que pesquisam "geriatra" | **Pausado**. Ver o item 5 |

Os anúncios usam 15 títulos e 4 descrições. A descrição 1 é fixada na posição 1, para que nome e CRM apareçam em todo anúncio: "Dra. Lays Reis, médica, CRM-BA 36245. Atendimento ao idoso em Vitória da Conquista." A pós-graduação não é mencionada, porque só poderia sê-lo com a expressão "NÃO ESPECIALISTA". Se a importação não fixar sozinha, fixe manualmente no editor do anúncio (ícone de alfinete).

## 4. Recursos do anúncio (antigas extensões)

- **Sitelinks:** Fale pelo WhatsApp; Como é o atendimento; Conteúdos de saúde; Onde fica.
- **Frases de destaque:** Atendimento Particular; Família Bem-vinda; Agendamento pelo WhatsApp; Bairro Candeias; Revisão de Medicamentos; Avaliação Global.
- **Snippet estruturado (Serviços):** Avaliação global; Revisão de medicamentos; Plano de cuidado; Acompanhamento.
- **Chamada:** (77) 99145-0430.
- **Mensagem/WhatsApp:** verificar na conta se o recurso de mensagem para WhatsApp está disponível. Se estiver, usar o mesmo número.
- **Local:** depende do Google Perfil da Empresa vinculado.

## 5. Ponto ético: palavra-chave "geriatra"

Comprar a palavra "geriatra" faz o anúncio aparecer para quem procura especialista. O texto do anúncio é verdadeiro e traz "NÃO ESPECIALISTA", mas o CRM pode entender a compra do termo como forma de se apresentar como especialista sem título registrado. Por isso o grupo foi criado **pausado**. Só deve ser ativado com decisão expressa da Dra. Lays Reis, que responde eticamente, e de preferência após o cadastro da pós-graduação no CRM.

## 6. Medição de resultados

1. Criar a propriedade no Google Analytics 4 e colocar o ID (G-XXXX) em `config.json`, campo `ga4_id`, no repositório do site. O site passa a registrar o evento `clique_whatsapp`, apenas com consentimento de cookies.
2. No Google Ads: Metas > Conversões > Importar > Google Analytics 4 > `clique_whatsapp`. Marcar como conversão principal.
3. O robô identifica a origem: quem chega pelo anúncio envia "Vim pelo anúncio do Google" no WhatsApp. Basta a recepção anotar em uma planilha quem agendou e quem compareceu.

## 7. Rotina de acompanhamento

| Quando | O que fazer |
|---|---|
| Diário, na 1ª semana | Conferir se os anúncios foram aprovados e se há cliques |
| Semanal | Relatório de termos de pesquisa: incluir negativas para buscas sem relação (vagas, cursos etc.) |
| Mensal | Custo por conversa no WhatsApp e por consulta agendada. Redistribuir a verba para o grupo que gera consultas |

## 8. Política de saúde do Google Ads

Anúncios de serviços médicos são permitidos, mas passam por revisão. Motivos comuns de reprovação: promessa de cura ou de resultado, termos de "antes e depois" e página de destino fora do ar. Os textos aqui foram escritos para evitar esses pontos. Requisitos de certificação mudam com o tempo e devem ser conferidos na Central de Políticas do Google Ads no momento da criação.
