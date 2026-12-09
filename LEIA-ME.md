# Almoço Resolvido — V5

Abra Almoco-Resolvido-170.html para a versão autônoma, com imagens e fontes incorporadas. Para hospedagem com arquivos separados, envie o conteúdo de dist.

## Oferta aplicada
- Completo primeiro: R$ 29,90, livro + quatro bônus.
- Básico: R$ 19,90. Clique abre a proposta de upgrade.
- Upgrade: R$ 24,90, R$ 5,00 a mais que o Básico, mesmos materiais do Completo.
- Recusa segue para o Básico e impede nova proposta na mesma sessão. X e Escape voltam à página.

## Conectar pagamento
Os três links estão vazios. Procure CHECKOUT_BASICO, CHECKOUT_COMPLETO e CHECKOUT_UPGRADE no script do HTML e preencha os respectivos links HTTPS. Configure o checkout promocional para cobrar R$ 24,90 e entregar o mesmo pacote Completo. Sem links, a página mostra um aviso de checkout não conectado.

Para manter o projeto reproduzível, altere as mesmas constantes em build.py e execute python build.py. Isso gera novamente index.html, o HTML autônomo e dist. upgrade.js e styles-upgrade.css são cópias extraídas para consulta.

## Eventos
O código envia eventos para window.dataLayer e CustomEvent almoco:analytics: view_plans, click_complete, click_basic, open_upgrade, accept_upgrade, decline_upgrade, close_upgrade, checkout_unavailable e begin_checkout. begin_checkout ocorre apenas com URL válida e navegação não interceptada. Nenhum evento Purchase é disparado. Conecte os eventos à sua ferramenta de análise; confirme compras pelo provedor de pagamento.

## Verificação
Fluxos de aceite, recusa, nova tentativa após recusa, fechamento por X/Escape e Completo direto conferidos no navegador com destinos de teste interceptados. Modal conferido em larguras de 320 e 390 px, sem transbordamento horizontal. Links de pagamento reais e confirmação de compra permanecem pendentes. O restante da apresentação foi preservado.

## Visual V5
Bônus 1 a 4 em caixas com estrelas; preço compacto de R$ 24,90 sem preço antigo; CTA direto; Nunito incorporada em seis pesos de 400 a 900, com leitura de corpo em 500 e títulos em 800. Sem cronômetro. Layout e botão conferidos em 320 e 390 px. Fluxo comercial preservado.
