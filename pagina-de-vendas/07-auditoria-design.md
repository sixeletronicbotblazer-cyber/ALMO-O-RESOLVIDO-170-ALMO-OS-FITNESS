# Auditoria final

Reformulação autorizada: nome, paleta, mockups e copy. Estrutura HTML estática preservada por ser o projeto funcional do usuário, sem migração desnecessária para React.

- Tokens #0C4137, #06D6A0 e #E6FBF6 aplicados; Nunito local 500/800/900 e variantes herdadas. Superfícies de vidro têm base opaca suficiente e texto escuro nas áreas claras.
- Página central de até 540px; desktop, tablet 768px e celulares 390/320px conferidos no navegador. Sem rolagem horizontal nos viewports testados.
- Hero mostra nome, objetivo, composição real do produto, mecanismo e CTA para amostras. CTA principal visível em viewport desktop usado.
- CTA intermediário e fecho levam à oferta; dois planos visíveis, Completo antes do Básico. Preços R$ 19,90/R$ 29,90; modal R$ 24,90, sem valor antigo.
- Rotas verificadas em fixture isolada: Completo 29,90; aceite upgrade 24,90; recusa Básico 19,90. Links fictícios usados apenas no teste local e excluídos dos arquivos de produção. Recusa por sessão, X/Escape e aviso sem checkout preservados.
- FAQ usa details/summary nativos; dialog com título acessível e restauração de foco. Alvos principais acima de 44px; foco visível. Movimento reduzido preservado.
- Três páginas de amostra são byte a byte iguais às aprovadas. Capas e composições rebranded inspecionadas. Bônus têm os mesmos nomes, quantidades e ordem nos cards, nos planos e no modal. Garantia 7 dias preservada.
- Públicos: principal é hipótese comercial (objetivo de emagrecer/rotina corrida); idosos e bariátricos secundários. Sem alegação de validação bariátrica ou resultado de peso. A limitação clínica é explícita no bloco e no FAQ.
- 12 imagens locais, 21 referências relativas válidas. JavaScript verificado com node --check. Gerador executado e saída estática conferida.
- Sem urgência fabricada, testemunhos, números de compradores ou Purchase simulado. Checkout/Pixel permanecem sem dados. Catálogo e bônus ainda em finalização, aviso de apresentação preservado.
- Sem medição laboratorial de LCP/INP/CLS; não se atribui desempenho numérico. Mockups WebP e lazy loading fora do hero.
- Publicação no GitHub autorizada explicitamente nesta solicitação.


Revisão de composição: Hero com capa plana, kit com tablet e iPhone junto à oferta, páginas internas nos dispositivos e amostras preservadas. Testado em 320/390px: sem overflow; avisos cabem no viewport, condição especial destacada, fechar interrompe sequência, oferta oculta avisos. JavaScript de ambos os scripts passa em node --check. As 20 mensagens são fatos sobre o produto e não compras inventadas.

Revisão atual: Hero substituída por cena realista com tablet, folhas e pessoa finalizando prato. Headline em dois grupos completos e responsivos. Títulos encurtados e argumentos repetidos reduzidos, preservados termos comerciais necessários. Conferidos 320/390/768px no navegador, com ausência de overflow nos títulos, parágrafos, CTAs e FAQ visíveis. Páginas internas sem alterações e dois scripts com sintaxe validada. Sem novos dados clínicos, promessas de peso ou mudanças nos pagamentos.

Revisão atual da cena: único iPad com receita, ingredientes cortados e panela durante preparo. Sem livro, papéis, pessoas ou prato servido. Hero ampliada à largura total de 305/375px nos testes móveis, sem bordas, raio ou sombra. Máscara de degradê integra topo e base ao fundo. Conferidos 320/390/768px sem overflow. Removida a moldura da composição de oferta; legenda mantém contraste claro sobre verde. Dois scripts validados com node --check; build estático regenerado.


Revisão surpresa: cinco perfis na seção Para quem é; header/subhero robustos; novo details/summary antes da oferta. Testados revelar, recolher e CTA até o Completo. Em 320px, nenhum overflow nos títulos, parágrafos, summaries e botões visíveis após correção do ícone. Em 390/768px, sem rolagem horizontal. Bônus extra sincronizado no Completo, legenda, upgrade e FAQ; Basic sem extra. Três scripts validados, páginas originais intactas. Autoria profissional é declaração do produtor, não auditoria do documento. Plano não é individualizado nem indicado automaticamente a pessoas idosas/bariátricas. Sem urgência falsa ou nome inventado. Links de checkout e Pixel continuam pendentes.
