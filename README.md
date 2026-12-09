# Semana Leve

170 receitas para quem quer emagrecer e vive na correria. Rebrand do projeto Almoço Resolvido.

## Publicar
Site estático com index.html na raiz, assets/ e fonts/ ao lado. Vercel configurada sem instalação ou build, output na raiz. Root Directory deve permanecer na raiz.

## Checkout e rastreamento
CHECKOUT_BASICO, CHECKOUT_COMPLETO e CHECKOUT_UPGRADE estão preenchidos com links Cakto (R$ 19,90 básico, R$ 29,90 completo, R$ 24,90 condição especial de upgrade). Eventos vão para dataLayer e almoco:analytics. Microsoft Clarity (zoioldfdql) e pixel Meta (900080772936894) ativos, com ponte dataLayer->fbq (ViewContent, InitiateCheckout, Open/Accept/DeclineUpgrade). Purchase só deve ser enviado com a confirmação real do provedor de pagamento.

## Prova social
Notificações de compra no canto inferior esquerdo: 20 exemplos ilustrativos (capitais e interior), "agora mesmo" a "há 9 minutos", primeira em 14s, cada 34-56s, 7s visível. Não sobrepõe dialogs. Para compras reais, conecte um webhook do checkout e substitua a lista EXAMPLES no script.

## Desenvolvimento
Edite diretamente index.html. Execute python tools/build.py para gerar dist e Semana-Leve.html autônomo. O pacote pronto não exige Python para abrir ou publicar.

## Integridade
As três amostras de receitas originais foram preservadas. Novo público: objetivo de emagrecimento e rotina corrida, com públicos secundários 60+ e pessoas que fizeram bariátrica. Não se apresenta o material como dieta bariátrica, protocolo pós-operatório ou resultado de perda de peso garantido. Catálogo de 170 receitas e bônus ainda precisam ser concluídos; checkout não conectado.

## Bônus extra
O Completo e o upgrade incluem também um plano alimentar geral de 1.500 kcal declarado pelo produtor como elaborado por nutricionista. A apresentação é ilustrativa; o PDF real ainda deve ser conectado à entrega pelo produtor. Não é prescrição individual nem protocolo bariátrico.
