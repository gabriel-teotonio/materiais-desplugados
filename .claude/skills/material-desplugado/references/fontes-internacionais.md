# Fontes internacionais de atividades desplugadas, robótica desplugada e pensamento computacional (4 a 14 anos)

Pesquisa da fase 1, feita em 2026-12-19. Escopo: o que existe lá fora, **sob qual licença exata**, e o que isso permite num **produto vendido** (PDFs imprimíveis de baixo ticket para professores brasileiros). Não é parecer jurídico: antes do lançamento, vale uma revisão de advogado de direito autoral.

Legenda do campo "Status da verificação":
- **VERIFICADO (curl)**: texto lido por mim na página/PDF/repositório oficial; o trecho está colado abaixo.
- **VERIFICADO (WebFetch)**: lido via WebFetch (modelo resumidor transcreve trechos); conferir o texto completo antes de depender.
- **INDÍCIO (busca)**: só resumo de buscador; NÃO é citação oficial.
- **NÃO VERIFICADO**: a página não abriu (403/anti-bot/login) ou não achei o texto.

Classes: **A** = reutilizável (com atribuição; atenção ao share-alike), **B** = só inspiração de conceito (NC/ND/sem licença clara), **C** = evitar (proíbe explicitamente comercialização/derivados, ou é material pago/proprietário).

---

## 0. Achados que mudam o plano (leia primeiro)

1. **CS Unplugged tem DUAS licenças diferentes, dependendo do site.**
   - Site novo `www.csunplugged.org` (v7.5.0), repositório `uccser/cs-unplugged`: **CC BY-SA 4.0** (permite uso comercial). Verificado.
   - Site "Classic" `classic.csunplugged.org` e livro PDF 2015: **CC BY-NC-SA** (proíbe uso comercial). Verificado.
   - Tradução **PT-BR de 2011** (UNICAMP/Luciano Porto Barreto) está em **CC BY-NC-ND** (nem adaptar pode). Verificado no próprio PDF.
   - Consequência: só o conteúdo do **site novo** (tópicos: Números binários, Estruturas de dados para busca, Detecção e correção de erros, Representação de imagem, Kidbots, Algoritmos de busca, Redes de ordenação) pode entrar num produto vendido, e **com share-alike** (ver seção 2).
2. **Code.org é CC BY-NC-SA 4.0 e o texto dos Termos fecha a porta**: "may only be used for noncommercial, computer science educational purposes" e permite cobrar de alunos só "so long as you do not ... restrict access to the resources behind a paywall". Vender PDF derivado = fora. Os vídeos são CC BY-NC-ND. Muitas lições embutem terceiros (Common Sense Education, marcas como Minecraft/Frozen). Classe B.
3. **As melhores fontes realmente reutilizáveis (A) são**: CS Unplugged novo (BY-SA), Barefoot e Teach Computing/NCCE (Open Government Licence, comercial permitido), Computing At School (BY-SA 3.0), Raspberry Pi Foundation (BY-SA), Google Be Internet Awesome (CC BY 4.0; ótimo para cidadania digital), Digital Technologies Hub AU (CC BY 4.0, parcialmente verificado), Bebras (templates BY-SA 4.0; conferir por tarefa).
4. **Hello Ruby, KIBO/DevTech, CSTA, Creative Computing (Harvard), Kodable, Teach Your Kids Code, Thinkersmith e todo o marketplace (TPT/Etsy)** são B ou C: servem para entender o que funciona, **não para copiar**.
5. **Ideias e mecânicas não têm direito autoral; a expressão (texto, ilustração, layout, arquivo) tem.** Lei 9.610/1998, art. 8º (texto oficial, planalto.gov.br, lido via WebFetch): "Não são objeto de proteção como direitos autorais ... I - as idéias, procedimentos normativos, sistemas, métodos, projetos ou conceitos matemáticos como tais; II - os esquemas, planos ou regras para realizar atos mentais, jogos ou negócios; III - os formulários em branco para serem preenchidos por qualquer tipo de informação, científica ou não, e suas instruções; ... VII - o aproveitamento industrial ou comercial das idéias contidas nas obras." Ou seja: o **mecanismo** "programar um colega-robô com cartões de seta" é livre; o **texto, desenho e diagramação** de um material específico não são. Estratégia segura: catalogar a mecânica (ver `catalogo-atividades-desplugadas.md`) e produzir texto, ilustração e layout **originais**. Cuidado com "forma muito próxima" (plágio da expressão) e com marcas/nomes de produto.
6. **Rastreabilidade**: guardar, para cada atividade do produto, a ficha "mecânica de origem + fonte + licença + o que foi alterado". Isso protege em disputa e cumpre o "indicate if changes were made" das licenças CC.

---

## 1. Tabela-resumo (30 fontes)

| # | Fonte | URL | Idade | Licença | Venda de PDF derivado? | Classe |
|---|---|---|---|---|---|---|
| 1 | CS Unplugged (site novo) | https://www.csunplugged.org/en/ | 5-14 | CC BY-SA 4.0 | Sim, com crédito + share-alike | **A (SA)** |
| 2 | CS Unplugged Classic (site + livro 2015) | https://classic.csunplugged.org/ | 5-14+ | CC BY-NC-SA 4.0 (site) / 3.0 (livro) | Não | B |
| 3 | CS Unplugged PT-BR 2011 + web UNICAMP | https://classic.csunplugged.org/books/ | 5-14 | CC BY-NC-ND (PDF 2011) | Não, nem adaptar | C |
| 4 | Computer Science Field Guide | https://csfieldguide.org.nz/en/ | 11-18 | CC BY-SA 4.0 | Sim, com SA | **A (SA)** (anos finais) |
| 5 | Code.org (CSF Cursos A-F, Hour of Code) | https://code.org/en-US/terms-of-service | 4-12 | Currículo CC BY-NC-SA 4.0; vídeos CC BY-NC-ND 4.0 | Não ("noncommercial"; sem paywall) | B |
| 6 | Barefoot Computing (UK, BCS/CAS) | https://www.barefootcomputing.org/terms-and-conditions | 5-11 | Open Government Licence (OGL) | Sim, com atribuição | **A** |
| 7 | Teach Computing Curriculum (NCCE/Raspberry Pi) | https://teachcomputing.org/terms-conditions | 5-16 | Open Government Licence v3.0 (salvo indicação) | Sim, com atribuição | **A** (conferir item) |
| 8 | Computing At School (CAS) | https://www.computingatschool.org.uk/cas-website-terms-of-use/ | 5-16 | CC BY-SA 3.0 (salvo indicação) | Sim, com SA | **A (SA)** |
| 9 | Raspberry Pi Foundation (projetos, Code Club) | https://www.raspberrypi.org/creative-commons/ | 7-16 | CC BY-SA | Sim, com SA | **A (SA)** |
| 10 | Digital Technologies Hub (Austrália) | https://www.digitaltechnologieshub.edu.au/terms-of-use/ | 5-14 | CC BY 4.0 (salvo indicação) | Sim, com crédito | **A** (parcial) |
| 11 | Bebras (desafios de pensamento computacional) | https://www.bebras.org/ | 6-18 | Templates 2022/2025: CC BY-SA 4.0 (tarefas antigas: variável) | Sim por tarefa, com SA | **A (cond.)** |
| 12 | Google Be Internet Awesome / Seja Incrível na Internet | https://beinternetawesome.withgoogle.com/en_us/educators | 7-12 | CC BY 4.0 (página EN-US) | Sim, com crédito (PT-BR: confirmar) | **A** |
| 13 | Google CS First / Exploring Computational Thinking | https://csfirst.withgoogle.com/ | 6-14 | Não verificado | ? | B |
| 14 | CSTA K-12 CS Standards | https://csteachers.org/k12standards/ | K-12 | CC BY-NC-SA 4.0 | Não (usar só como referência cruzada) | B |
| 15 | Hello Ruby (Linda Liukas) | https://www.helloruby.com/terms-of-service | 4-9 | CC BY-NC-SA 4.0 + ToS | Não ("Sell the material" é proibido) | C |
| 16 | ScratchJr / KIBO / DevTech (Marina Bers) | https://sites.bc.edu/devtech/ | 4-8 | CC BY-NC-SA 3.0 (PDFs KIBO) | Não | B |
| 17 | Bee-Bot / Blue-Bot (TTS) e tapetes | https://www.tts-group.co.uk/ | 4-8 | Sem licença; marca TTS | Não | C (marca) / B |
| 18 | Kodable (guia desplugado) | https://www.kodable.com/learn/unplugged-coding-activities | 5-10 | "All Rights Reserved" | Não | B |
| 19 | Lightbot (Hour of Code / unplugged) | https://lightbot.com/ | 4-12 | Não verificado | ? | B |
| 20 | Cargo-Bot (iPad) | App Store | 8+ | Não verificado (app comercial) | n/a | B |
| 21 | Thinkersmith ("My Robotic Friends", "Traveling Circuits") | PDF em kidsakoder.no (baixado) | 5-12 | "Creative Commons" + cláusula anti-comercialização | Não | C (documento) |
| 22 | Teach Your Kids Code | https://teachyourkidscode.com/unplugged-coding-activities/ | 4-10 | "© 2026 Teach Your Kids Code" | Não | B |
| 23 | Creative Computing Curriculum (Harvard) | https://creativecomputing.gse.harvard.edu/guide/ | 8-14 | CC BY-NC-SA 4.0 | Não | B |
| 24 | TPT / Etsy (best-sellers "unplugged coding") | https://www.teacherspayteachers.com/ | 4-12 | Direitos reservados do vendedor | Não | C (só pesquisa de mercado) |
| 25 | Common Sense Education (cidadania digital) | https://www.commonsense.org/education/ | 5-18 | INDÍCIO: CC BY-NC-ND ("No remixing") | Não | C |
| 26 | CS4FN (Queen Mary) | https://www.cs4fn.org/ | 9-14 | Não verificado (bloqueio Cloudflare) | ? | B |
| 27 | Twinkl / TES / blogs / Pinterest | vários | 4-10 | Por item; em geral direitos reservados | Não | C |
| 28 | Kids Computing Lab; "Ready, Set, Code" | - | - | Não localizei fonte com esses nomes exatos | - | - |
| 29 | Hour of Code (Thinkersmith / Code.org) PDFs | ver 5 e 21 | 5-12 | ver 5 e 21 | Não | B/C |
| 30 | Scratch/ScratchJr (código-fonte) | https://github.com/scratchfoundation/scratchjr | - | Código BSD-3 (MIT copyright); não cobre currículo/artes | n/a (software) | B |

Preços de mercado (indicativos, de resumos de busca, não conferidos na página): TPT "Unplugged Coding for Beginners" US$ 42 (de US$ 60); "Coding Unplugged" (20 atividades) US$ 28 (de US$ 40); "Hop Scotch Coding bundle" US$ 19,99 (de US$ 49,50); "Spring Coding BUNDLE" US$ 14,95; "Unplugged Coding All Year BUNDLE" ~US$ 24-35, nota 4,9 com mais de 1.000 avaliações. Etsy: itens soltos US$ 2-4; "Binary Birthday Bracelet Worksheet" US$ 2,50 (247 avaliações); "Coding Escape Room" ~US$ 6,74; "Coding for Kids Without Computers" currículo US$ 12,99; placemats de binário ~£4,69.

---

## 2. Como o share-alike (SA) afeta um PDF vendido (vale para CS Unplugged novo, Field Guide, CAS, Raspberry Pi, Bebras, OpenMoji)

Textos oficiais (verificados por curl):

- Deed CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/): "**Share** — copy and redistribute the material in any medium or format for any purpose, **even commercially**. **Adapt** — remix, transform, and build upon the material for any purpose, **even commercially**." "**ShareAlike** — If you remix, transform, or build upon the material, you must distribute your contributions under the **same license** as the original." "**No additional restrictions** — You may not apply legal terms or technological measures that legally restrict others from doing anything the license permits."
- Legalcode BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/legalcode.en): "Adapted Material means material ... derived from or based upon the Licensed Material and in which the Licensed Material is translated, altered, arranged, transformed, or otherwise modified in a manner requiring permission under the Copyright and Similar Rights held by the Licensor."
- FAQ oficial (https://creativecommons.org/faq/): "All Creative Commons licenses (including the version 4.0 licenses) allow licensed material to be included in collections such as anthologies, encyclopedias, and broadcasts. You may choose a license for the collection, however this does not change the license applicable to the original material."
- Política do próprio UCCSER (https://uccser.github.io/technical-documentation/licencing): "For some projects we allow commerical use ... While allowing commerical use may [allow] others to legally sell a copy of our projects for a profit, we ensure our free projects are easily discoverable."

Leitura prática:
- **Traduzir/adaptar uma atividade do CS Unplugged novo é "Adapted Material"**: a sua adaptação (texto em PT-BR, cartões redesenhados) sai em **CC BY-SA 4.0**. Você **pode vender** (comercial é permitido), mas **o comprador pode legalmente copiar e redistribuir aquela parte**, inclusive de graça. Não dá para pôr "proibida a reprodução" nessas páginas, nem proteger o PDF com trava técnica que impeça cópia daquela parte ("No additional restrictions").
- **Se o PDF for uma "coleção"** (atividades próprias + algumas páginas CC BY-SA claramente separadas e creditadas), a coleção pode ter seus termos, mas as páginas BY-SA continuam BY-SA. Recomendação: **isolar** o conteúdo derivado de SA em um módulo/apêndice rotulado ("Atividade adaptada de CS Unplugged, CC BY-SA 4.0") e manter o restante do produto com conteúdo 100% original.
- **Risco de negócio, não só jurídico**: qualquer material SA vendido pode ser republicado de graça. Por isso, a estratégia de menor risco e maior valor é **usar CS Unplugged/Barefoot/NCCE como base pedagógica e criar mecânicas e arte originais**, com SA aplicado apenas onde houver adaptação direta.
- **OGL (Barefoot, NCCE) e CC BY** (BIA, DT Hub) **não têm share-alike**: você pode adaptar e vender o resultado sob os seus termos, só com a atribuição.
- **NC (Code.org, KIBO, CSTA, Creative Computing, CS Unplugged Classic, Hello Ruby)**: definição oficial (https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en): "NonCommercial means not primarily intended for or directed towards commercial advantage or monetary compensation." Produto à venda = comercial. Mesmo "gratuito mas como isca de venda" é arriscado.

---

## 3. Fichas por fonte

### 1. CS Unplugged (site novo) — Classe A (SA)
- **URL**: https://www.csunplugged.org/en/ (v7.5.0 no rodapé) | repositório https://github.com/uccser/cs-unplugged | idiomas do site: EN, DE, ES, FR, Te Reo Māori, ZH (não há PT).
- **Idade**: 5-14 (por tópico: Binary numbers 5-10; Data structures for searching 11-14; Error detection 5-10; Image representation 5-10; Kidbots 5-10; Searching algorithms 5-10; Sorting networks 5-14).
- **Tipos**: jogos corporais em grade no chão (Kidbots), cartas, mapas, cordas, giz, impressos gerados sob demanda (arrows, grid, left-right cards, job badges, binary cards, parity cards, pixel painter, sorting network, searching cards, treasure island, train stations, modulo clock, piano keys, barcode checksum, run-length encoding). Baixei 20 desses impressos em `research/fontes-pdf/intl/csunplugged-new-printable-*` (A4, padrões de cada formulário).
- **Conceitos**: sequência, depuração, papéis de equipe (programador/testador/robô), binário, paridade e correção de erro, imagem como pixels, compressão (run-length), busca linear/binária, ordenação (redes), modulo, codificação de barras.
- **Estrutura de plano (verificada na lição Kidbots "Rescue Mission")**: Duração; Faixa etária e nº da lição; Printables (com descrição de uso, ex.: "Cut these squares out for students"); Classroom resources; Table of contents; **Key questions**; **Lesson starter**; **Lesson activities** (fala sugerida do professor + "Teaching observations"); **Applying what we have just learnt**; **Lesson reflection**; **Computational Thinking** (ligações por conceito); **Learning outcomes** (cada resultado etiquetado com área do currículo: Matemática, Computação, Letramento).
- **Licença exata (VERIFICADO curl)**: rodapé de todas as páginas: "The CS Unplugged material is open source on GitHub, and this website's content is shared under a Creative Commons Attribution-ShareAlike 4.0 International license. The CS Unplugged is a project by the Computer Science Education Research Group at the University of Canterbury, New Zealand. Icons provided generously by icons8." Página About: "All of the activities that we provide are open source – they are released under a Creative Commons Attribution-ShareAlike licence, so you can copy, share and modify the material." README do GitHub: "The content of this project itself is licensed under the Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) licence ... Markdown files located within the csunplugged/topics/content/ directory. Images located within the csunplugged/static/img/ directory." Arquivo `LICENCE-CONTENT`: "Attribution-ShareAlike 4.0 International". URL da licença: https://creativecommons.org/licenses/by-sa/4.0/
- **Permite num produto vendido**: copiar, traduzir, adaptar e vender, "even commercially", com (a) crédito ao CS Unplugged/University of Canterbury, link da licença e indicação de alterações; (b) a **parte adaptada sai em CC BY-SA 4.0**; (c) sem restrição técnica ou contratual adicional sobre essa parte. **Cuidados**: os ícones são do icons8 (terceiros, não necessariamente cobertos por BY-SA; não reutilizar os ícones, redesenhar); logotipos UC/Google/Microsoft não se reutilizam; os vídeos têm termos próprios (não verificados).

### 2. CS Unplugged Classic — Classe B
- **URL**: https://classic.csunplugged.org/ | livro: https://classic.csunplugged.org/documents/books/english/CSUnplugged_OS_2015_v3.1.pdf (baixado, 243 págs).
- **Idade**: 5 a 14+; **Tipos**: ~25 atividades (Contar pontos, Truque das cartas, Vinte palpites, Batalha naval, Mais leve e mais pesado, Beat the Clock, Muddy City, Orange Game, Tablets of Stone, Treasure Hunt/autômatos, Marching Orders, criptografia, Turing Test etc.).
- **Estrutura de plano (VERIFICADA no PDF, repetida em cada atividade)**: **Summary** → **Curriculum Links** → **Skills** → **Ages** → **Materials** → introdução/demonstração → **Activity** → **Worksheets** → **Variations/Extensions** → **What's it all about?** → soluções.
- **Licença exata (VERIFICADO curl)**: site classic: "The material is available free of charge, and is shared under a Creative Commons BY-NC-SA licence ... this website's content is shared under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license." Livro 2015 (PDF, p. ii): "It is distributed under a Creative Commons Attribution-NonCommercial-ShareAlike licence ... you include attribution to the authors, you do not use this book for commercial purposes, and if you alter, transform or build upon this work, you share under the same or similar license. ... CC BY-NC-SA 3.0."
- **Permite**: apenas uso não comercial. **Não** usar texto, figuras ou cartões. **Livre**: as mecânicas (art. 8º Lei 9.610) e a estrutura pedagógica geral.

### 3. CS Unplugged em português (2011) — Classe C
- **URL**: https://classic.csunplugged.org/documents/books/portuguese/CSUnpluggedTeachers-portuguese-brazil-feb-2011.pdf (baixado, 113 págs; "thanks to Luciano Porto Barreto") | versão web UNICAMP http://desplugada.ime.unicamp.br/index.html (página mínima; licença NÃO verificada).
- **Licença exata (VERIFICADO no PDF)**: "Este livro é distribuído sob a licença Creative Commons Attribution-NonCommercial-NoDerivs, o que significa que você é livre para copiar, distribuir e exibir este livro, desde que não faça alterações ao conteúdo ... Você não pode usar este livro para fins comerciais e não pode alterar, transformar ou adaptar o seu conteúdo."
- **Permite**: nada comercial, **nenhuma adaptação**. Não copiar a tradução. Tradução própria só do conteúdo do site novo (BY-SA) ou mecânica reescrita do zero.

### 4. Computer Science Field Guide — Classe A (SA), foco anos finais
- **URL**: https://csfieldguide.org.nz/en/ | **Idade**: 11-18. **Licença (VERIFICADO curl)**: rodapé: "this website's content is shared under a Creative Commons Attribution-ShareAlike 4.0 International license." (mesmo projeto UCCSER; ícones icons8.)
- **Uso**: mesma regra do item 1. Bom para anos finais (algoritmos, dados, segurança). Tem versão em ES e PL, não PT.

### 5. Code.org (CSF Cursos A-F, Hour of Code, Pre-reader) — Classe B
- **URL**: https://code.org/en-US/terms-of-service (tabela de licenças) | lições em https://studio.code.org/s/coursea-2025 etc. (site agora marca "CodeAI"). **Português (Brasil) está disponível** no seletor de idioma.
- **Idade**: 4-12 (Cursos A-F, mais Pre-reader Express). **Lições desplugadas (extraídas dos dados das páginas dos cursos)**: A: "Going Places Safely" (Common Sense Education), "Happy Maps" (Flurb), loops com Flurb, "Move and shout" (controle remoto gigante, eventos). B: pegada digital, "Program your classmates", "Dance Party" (loops), "Let's learn about apps", controle remoto. C: "meanness"/cyberbullying, "program classmates as robots" (build), mesma ideia com loops, jogo de eventos, **"Binary Bracelets"**. D: senhas, "program your classmate to draw pictures", condicionais em jogo de pontos. E: upstander, segurança online, funções (songwriting), propriedade e compartilhamento. F: bullying, mad-libs para parâmetros/funções, como a informação viaja na Internet.
- **Estrutura de plano (VERIFICADA nos dados da lição)**: Overview, **Purpose**, **Preparation**, **Objectives**, **Vocabulary**, Resources (manipulatives, worksheets), **Activities em três blocos: Warm Up / Activity / Wrap Up**, **Assessment opportunities**, **Standards** (CSTA 2017), duração em minutos, flag "unplugged".
- **Licença exata (VERIFICADO curl, ToS https://code.org/en-US/terms-of-service)**: "CodeAI curriculum and tutorial materials (other than proprietary videos and third-party artwork): Creative Commons BY-NC-SA 4.0 licence (subject to express conditions below)". "**The CodeAI curriculum and tutorial materials may only be used for noncommercial, computer science educational purposes. You may use these CodeAI resources in a classroom where you charge students a fee to cover such costs as instructor compensation, venue, snacks, etc., so long as you do not represent the CodeAI resources as your own creation or restrict access to the resources behind a paywall. Except as set forth above, you may not otherwise use CodeAI materials for commercial purposes.**" Vídeos: "Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 ... (5) if access to such redistributed Content or Services is provided free of charge." Artes de terceiros: "The artwork used in our tutorials is copyrighted and use of these tutorials does not grant you any rights to use the artwork in any other manner." Marcas (Minecraft, Frozen, Angry Birds, Star Wars etc.) listadas como de terceiros. Contato comercial: "If you are interested in licensing CodeAI materials for commercial purposes, contact us."
- **Permite**: inspiração de conceito. Evitar replicar "Happy Maps/Flurb", "Binary Bracelets" e textos. Downloads: os PDFs antigos (`/files/CSF_...pdf`) estão 404; planos só em HTML.

### 6. Barefoot Computing — Classe A
- **URL**: https://www.barefootcomputing.org/ | termos: https://www.barefootcomputing.org/terms-and-conditions | **Idade**: 5-11 (Key Stage 1-2). Ligado ao **Computing At School / BCS**.
- **Tipos**: planos de aula e atividades desplugadas por conceito (algoritmos, decomposição, padrões/generalização, abstração, avaliação/depuração, lógica), ligadas aos 6 conceitos de pensamento computacional e a "approaches" (tinkering, creating, debugging, persevering, collaborating).
- **Estrutura de plano**: guia do professor, recursos e avaliação (conforme a descrição do projeto; **NÃO VERIFICADO neste run**: os materiais exigem login/cadastro, que não fiz).
- **Licença exata (VERIFICADO curl)**: "In accessing our website, you agree: 1. to use the materials on this website only in accordance to the Open Government License ... 2. to use the form of the attribution statement below". Atribuição obrigatória: "© Barefoot ® 2020. This material is owned by Barefoot, managed by Computing at School (part of BCS, The Chartered Institute for IT) which aims to help primary school teachers in the UK to deliver the computing curriculum, and is licensed under the Open Government Licence." Também: "It is your responsibility to ensure the resources are the latest version."
- **OGL v3.0 (VERIFICADO curl, https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)**: "You are free to: copy, publish, distribute and transmit the Information; adapt the Information; **exploit the Information commercially and non-commercially** for example, by combining it with other Information, or by including it in your own product or application." Condição: reconhecer a fonte com a declaração do provedor. **Exclusões**: dados pessoais; "third party rights the Information Provider is not authorised to license"; marcas e logotipos; e "does not grant you any right to use the Information in a way that suggests any official status or that the Information Provider ... endorse you".
- **Permite**: adaptar e vender com a declaração exata acima. **Cuidados**: "Barefoot" é marca registrada (®): não usar o nome no título do produto; imagens de terceiros dentro dos recursos não estão cobertas; baixar com cadastro significa aceitar os termos do site (conferir antes de automatizar). Fonte secundária de ótima qualidade pedagógica (currículo inglês).

### 7. Teach Computing Curriculum (NCCE) — Classe A (verificar por item)
- **URL**: https://teachcomputing.org/curriculum | https://curriculum.teachcomputing.org/ | termos https://teachcomputing.org/terms-conditions | criado pela Raspberry Pi Foundation para o National Centre for Computing Education. **Idade**: 5-16 (KS1-KS4). Unidades KS1 incluem "robot algorithms" e programação com Bee-Bot.
- **Download**: exige conta STEM Learning ("Create an account / Log in"); **não criei conta**; as URLs dos guias do professor (KS1, KS2) retornaram 404/expiradas. **Estrutura de plano: NÃO VERIFICADO** (apenas indício de busca: guia do professor + planos de aula + avaliação).
- **Licença exata (VERIFICADO curl, "4. Intellectual Property")**: "The teaching resources accessed via the website are published under the Open Government License v 3.0 unless expressly stated otherwise. Any resources including copyrighted works by third parties is reproduced for teaching purposes and on a non-commercial basis only in order to fall under the exemption set out in section 33 of the Copyright Designs and Patents Act 1988." Também: "If reference to a copyright license is provided by us on this website then such license information should be used as a guide only; please contact the owner if you wish to reuse the content."
- **Permite**: igual ao Barefoot (OGL). **Atenção**: itens de terceiros dentro dos materiais só estão ali para uso não comercial; checar por item. Guias do professor KS1/KS2 declaram "free, editable under the Open Government Licence" (INDÍCIO de busca).

### 8. Computing At School (CAS) — Classe A (SA)
- **URL**: https://www.computingatschool.org.uk/ | termos https://www.computingatschool.org.uk/cas-website-terms-of-use/ | **Idade**: 5-16.
- **Licença exata (VERIFICADO curl)**: "All the resources on this site are provided under the Creative Commons Attribution-Share Alike 3.0 Licence, unless explicitly stated otherwise."
- **Permite**: com SA e crédito. Muitos arquivos do "CAS Community" exigem login e são contribuições de membros (cada autor pode indicar outra licença). **INDÍCIO**: páginas legais do BCS dizem que material de membros permanece do membro. Baixar exige cadastro (não feito).

### 9. Raspberry Pi Foundation (learning resources, Code Club, projetos) — Classe A (SA)
- **URL**: https://www.raspberrypi.org/creative-commons/ | **Idade**: 7-16 (Scratch, Python, Physical Computing; poucos desplugados).
- **Licença exata (VERIFICADO curl)**: "Our learning resources and documentation are released under a Creative Commons licence ... The licence we use is CC BY-SA (attribution and share-alike) ... You are free: to Share ... and to Remix – to adapt the material. Under the following conditions: Attribution – You must attribute the materials to the Raspberry Pi Foundation".
- **Atenção**: "Experience CS" (sucessor do Google CS First) e "The Computing Curriculum": licença **NÃO verificada** (a página legal acima não cita).

### 10. Digital Technologies Hub (Education Services Australia) — Classe A (parcial)
- **URL**: https://www.digitaltechnologieshub.edu.au/ | termos https://www.digitaltechnologieshub.edu.au/terms-of-use/ | **Idade**: F-10 (5-16). Tem página "Teaching unplugged".
- **Status**: página bloqueada para curl e WebFetch (403). **INDÍCIO (busca)**: "unless indicated otherwise, the Content may be used in accordance with the Creative Commons Attribution 4.0 International (CC BY 4.0) licence"; conteúdo com outra licença CC segue a dele; "Content with no licence is free for non-commercial educational use". Há itens CSER sob CC BY-NC-SA 4.0. **NÃO VERIFICADO diretamente**: confirmar no navegador antes de usar qualquer item.
- Lista guia "Computational Thinking Concepts Guide" (Google for Education, indicada como CC BY 4.0, INDÍCIO).

### 11. Bebras — Classe A (condicional)
- **URL**: https://www.bebras.org/ (site não abriu por curl) | modelo de tarefa 2025 https://ucitelji.hr/wp-content/uploads/2025/02/2025-XY-01-eng.html
- **Idade**: 6-18, tarefas de pensamento computacional em formato de questão (sem computador).
- **Licença exata (VERIFICADO curl, template de tarefa)**: "Copyright © 2025 Bebras – International Challenge on Informatics and Computational Thinking. This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License." Página antiga do CAS (2016) lista CC BY-NC-SA 4.0 (INDÍCIO). Guia de soluções AMT 2015 (baixado, 56 págs): **sem texto de licença** no PDF; tratar como B.
- **Permite**: tarefas com a licença BY-SA 4.0 impressa podem ser adaptadas e vendidas com SA e crédito (inclusive os desenhos/autores listados no campo "Graphics ... license" do template). Confirmar por tarefa; as da AMT/países têm direitos por organização nacional. Bebras Brasil: **NÃO verificado**.

### 12. Google Be Internet Awesome ("Seja Incrível na Internet") — Classe A
- **URL**: https://beinternetawesome.withgoogle.com/en_us/educators | PT-BR: https://beinternetawesome.withgoogle.com/pt-br_br/ | **Idade**: 7-12 (a versão PT-BR diz "entre a 2ª e a 6ª séries").
- **Conteúdo**: 5 lições (Compartilhe com cuidado; Não caia em armadilhas; Proteja seus segredos; É legal ser gentil; Na dúvida, fale com alguém) com atividades e fichas. Baixei `google-bia-curriculum-en-2023` (158 págs) e `google-seja-incrivel-na-internet-curriculo-pt-br-2019` (96 págs).
- **Estrutura**: Guia do educador (carta para pais, FAQ) → Lição → Atividades numeradas → Interland (jogo) → fichas.
- **Licença exata (VERIFICADO curl, página EN-US)**: "This work is licensed under a Creative Commons Attribution 4.0 International License." (https://creativecommons.org/licenses/by/4.0/). A mesma página afirma "Are free for everyone ... Don't require any personal information or login."
- **Atenção**: a página **PT-BR não traz o texto da licença legível** e o PDF PT-BR 2019 **não contém aviso de licença** no texto. Tratar a versão PT-BR como B até confirmar com o Google; usar a EN (CC BY 4.0) como base e fazer **tradução e adaptação próprias** com crédito. Marca "Google", "Interland", "Be Internet Awesome" não se usam no título. CC BY **não tem SA**.

### 13. Google CS First / Exploring Computational Thinking — Classe B
- **URL**: https://csfirst.withgoogle.com/ (migra para "Experience CS" da Raspberry Pi) | ECT: https://edu.google.com/.../exploring-computational-thinking/ | **Idade**: 6-14.
- **Licença**: **NÃO VERIFICADO**. A página de termos do CS First só tem "Terms of Service" genérico. INDÍCIO: guia "Computational Thinking Concepts Guide" em CC BY 4.0; lições ECT sem declaração localizada. Usar apenas definições de conceitos (livres) e não copiar lições.

### 14. CSTA K-12 CS Standards — Classe B (referência cruzada)
- **URL**: https://csteachers.org/k12standards/ | licença (VERIFICADO WebFetch): "Individuals and organizations are free to download, print, share, and adapt the materials in whole or in part, as long as they provide proper attribution, use for non-commercial purposes, and share contributions or derivations under the same license." Contato: standards@csteachers.org. Ícone "cc by nc sa" (BY-NC-SA 4.0; busca confirma).
- **Uso**: citar o **código** do padrão (ex.: "1A-AP-08") em quadro de alinhamento internacional é referência factual, mas não reproduzir o texto dos padrões em produto vendido sem licença. O produto brasileiro deve alinhar à **BNCC Computação (domínio público: ato oficial, Lei 9.610 art. 8º IV)**, ver pesquisa BNCC.

### 15. Hello Ruby — Classe C
- **URL**: https://www.helloruby.com/play (atividades web: Bits, Sort and Filter, Count and Graph, Dataselfie, Vlogger, Software or Hardware?, Who's who?, Computer Scavenger Hunt, Input or output?, On/off button, Makes Sense, Packet switching, Hiding in Plain Sight, CAPTCHA, Make your Own Robot, Future computers, Print Your Own Microchip, Jump Through a Program, Pocket treasures...) | **Idade**: 4-9.
- **Licença exata (VERIFICADO curl, https://www.helloruby.com/terms-of-service)**: "Hello Ruby by Hello Ruby is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License ... Permissions beyond the scope of this license may be available at www.helloruby.com/terms-of-service." Condições para trabalhos derivados em oficinas: "Share for free! Non-commercial purposes only allowed. ... Keep it within reasonable limits – a few exercises or lesson plans are fine, but if you're working on a whole workbook's full of materials, please check with us first!" ToS (VERIFICADO WebFetch): proíbe "Host a paid event while using Hello Ruby as the single or main source of material" e "Sell the material you created based on Hello Ruby for your event"; cópia só para "personal use only".
- **Uso**: **só inspiração de temas**. Personagens (Ruby, Hello Ruby) e arte são protegidos; nada de derivados vendáveis. Para adaptação comercial, pedir licença (hello@helloruby.com).

### 16. ScratchJr / KIBO / DevTech (Marina Bers) — Classe B
- **URL**: https://sites.bc.edu/devtech/ e CAL https://sites.bc.edu/codingasanotherlanguage/ | **Idade**: 4-8 (KIBO, ScratchJr).
- **Baixados**: "Robotic Animals" (KIBO, 8 págs) e "Sensing the World Around Us" (13 págs).
- **Estrutura de plano (VERIFICADA no sumário do PDF)**: Introdução ao currículo; Pacing; Materiais; Quadro pedagógico (PTD, "Positive Technological Development"); Gestão de sala; Avaliação dos alunos; Quadros acadêmicos atendidos; Lições numeradas (Sturdy Building, What is a Robot?, What is Programming?, Sensors, Repeats, Ifs, Animal Project); Apêndices de materiais.
- **Licença exata (VERIFICADO no PDF)**: "licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported License. Under this license, you may use and adapt this work but you must attribute the work to the DevTech Research Group. You may not use or adapt this work for commercial purposes. © 2015, DevTech Research Group, Tufts University." CAL-ScratchJr: INDÍCIO de busca diz BY-NC-SA 3.0 em material Tufts e 4.0 em slides recentes (versão **não confirmada**).
- **Código do ScratchJr (VERIFICADO curl, LICENSE no GitHub)**: "Copyright (c) 2016, Massachusetts Institute of Technology. All rights reserved. Redistribution and use in source and binary forms ... are permitted" (BSD-3). Isto cobre o software, não o currículo nem as artes.
- **Uso**: inspiração (robôs inspirados em animais, sensores, "repeat", "if"). KIBO é marca da KinderLab.

### 17. Bee-Bot / Blue-Bot (TTS) e tapetes de grade — Classe C (marca)/B
- **URL**: https://www.tts-group.co.uk/ (produto "transparent grid mat" sem termos de cópia visíveis) | tapetes de terceiros (TES/STEM Learning: "Category Three Content"; Twinkl: itens pagos) | Terrapin: https://resources.terrapinlogo.com/robots/learning_mats/about.
- **Licença**: **NÃO verificada** (nenhum termo localizado). "Bee-Bot" e "Blue-Bot" são marcas da TTS; tapetes "compatíveis com Bee-Bot" são vendidos. Um item TES na busca vem marcado CC BY-SA, **válido só para aquele item**.
- **Uso**: a **mecânica de grade 15x15 cm com cartões de comando** é livre (art. 8º); produzir tapetes e cartões **originais**, sem citar a marca no título.

### 18. Kodable — Classe B
- **URL**: https://www.kodable.com/learn/unplugged-coding-activities | **Idade**: K-5.
- **Atividades (lidas)**: Code a Friend, Origami Without Instructions, Treasure Obstacle Course (sequência); Follow the Leader, If This Then...Art!, Rock-Paper-Scissors (condições); A Loopy Routine (laços); Lyrical Function Finder, Beaded Bracelets (funções); Nature Scavenger Hunt (propriedades); capstones: Build a Board Game, Choose-Your-Own-Adventure Story, Invent a Useful Tool.
- **Licença (VERIFICADO WebFetch)**: "© 2026 SurfScore, Inc. dba Kodable. All Rights Reserved." Sem licença de reuso. Uso: mecânicas (ideias) livres, texto não.

### 19. Lightbot / 20. Cargo-Bot — Classe B (não verificados)
- Lightbot (jogo de programação com comandos de seta e procedimentos) tem materiais "Hour of Code"; **licenças NÃO verificadas**. Cargo-Bot é app de iPad (programar guindaste), não material desplugado. Uso: apenas o conceito de "programa com subrotinas P1/P2" como mecânica livre.

### 21. Thinkersmith "My Robotic Friends" / Traveling Circuits — Classe C
- PDF baixado: `kidsakoder-my-robotic-friends-figurer` (parte da atividade, tradução norueguesa).
- **Licença exata (VERIFICADO no PDF)**: "Copyright ©2013 Thinkersmith ... This version of the Traveling Circuits lesson 'My Robotic Friends' is brought to you under Creative Commons, with the understanding that any user may share, copy, adapt or transmit the work as long as the work is attributed to Thinkersmith and Traveling Circuits. **No part of this can be re-sold or commercialized without the written permission of Thinkersmith.**"
- **Uso**: proibido comercializar. A mecânica ("programar humano-robô para empilhar copos") é livre; o texto/figuras não. Derivado SciGirls (`scigirls-my-robot-friend-discovere`, 6 págs): **sem aviso de licença no PDF**; indício de CC BY-NC-SA 4.0.

### 22. Teach Your Kids Code — Classe B
- https://teachyourkidscode.com/unplugged-coding-activities/ | **Atividades (lidas)**: Hopscotch Re-imagined (setas de giz em amarelinha numerada, sequência e laços), Simon Says (decomposição + comandos válidos), Treasure Hunt, Follow The Leader (pares se-então), Find the Leaf (regras por cor de folha), Water Gun Coding (grade de giz).
- **Licença**: só "© 2026 Teach Your Kids Code." Sem reuso. Mecânicas livres; texto não.

### 23. Creative Computing Curriculum (Harvard GSE) — Classe B
- https://creativecomputing.gse.harvard.edu/guide/ | **Idade**: 8-14 (Scratch). **Licença (VERIFICADO curl)**: "This work is licensed under CC BY-NC-SA 4.0". Uso: inspiração pedagógica (design journals, "remix", "debug it").

### 24. TPT / Etsy (best-sellers) — Classe C
- **Padrões de mercado observados (descrição/preço apenas)**: pacotes de "unplugged coding" com 20 atividades; "Hop Scotch Coding" (amarelinha com setas); "Code the Bee" (grid com abelha); "Binary Bracelet" (US$ 2,50, 247 avaliações); "Coding Escape Room" (sala de fuga em papel, 3º-5º); "Robot Unit Study" (4-6 e 7-10); "Binary Code Placemats"; bundles "All Year" e "PreK Coding". Preço típico: US$ 2-4 por atividade avulsa, US$ 15-42 pacotes.
- **Direitos**: cada produto tem licença de uso do comprador (normalmente "single classroom"), proíbe revenda e redistribuição. **Não baixei produtos pagos.** TPT/Etsy bloqueiam curl/WebFetch (403); dados vêm de resumos de busca e não foram conferidos em página.

### 25. Common Sense Education — Classe C
- Usado em lições de Code.org (cabeçalho "originally created by Common Sense Education"). **INDÍCIO (busca)**: rodapé dos PDFs: "Lessons are shareable with attribution for noncommercial use only. No remixing permitted." (compatível com CC BY-NC-ND). Currículo em arquivamento (dez/2026) e substituído por "Digital Literacy & Well-Being". **NÃO VERIFICADO** na página oficial atual.

### 26-28. CS4FN, Twinkl/TES/blogs/Pinterest, "Kids Computing Lab"/"Ready, Set, Code"
- **CS4FN**: Cloudflare bloqueou o acesso (NÃO VERIFICADO). Presumir direitos reservados até conferir.
- **Twinkl, TES, blogs, Pinterest**: material de terceiros; direitos reservados salvo indicação. Usar apenas para ver tendência. Blogs úteis para ideias de mecânica: Teach Your Kids Code, Kodable, Little Bins for Little Hands (pack pago), Code Club Australia (blocos Scratch imprimíveis, licença não verificada).
- **"Kids Computing Lab" / "Ready, Set, Code"**: busca com esses nomes exatos não retornou fonte. Podem ser nomes de produtos pagos ou de outro idioma; sem dados, não classificados.

---

## 4. Estruturas de plano de aula observadas (para o template do produto)

| Fonte | Seções verificadas |
|---|---|
| CS Unplugged novo | Duração, Idades, Printables, Classroom resources, Key questions, Lesson starter, Lesson activities (+ Teaching observations), Applying what we have just learnt, Lesson reflection, Computational Thinking, Learning outcomes por área |
| CS Unplugged Classic | Summary, Curriculum Links, Skills, Ages, Materials, Activity, Worksheets, Variations/Extensions, What's it all about?, Solutions |
| Code.org | Overview, Purpose, Preparation, Objectives, Vocabulary, Resources, Warm Up / Activity / Wrap Up, Assessment opportunities, Standards (CSTA) |
| KIBO (DevTech) | Introdução, Pacing, Materiais, Quadro pedagógico, Gestão de sala, Avaliação, Quadros acadêmicos, Lições, Apêndices |
| Seja Incrível na Internet | Guia do educador (carta aos pais, FAQ), Lição, Atividades numeradas, jogo, fichas |
| Barefoot / NCCE | "Teacher guide, resources, assessment" (descrição; **não verificado por login**) |

**Template sugerido para o produto (síntese, original)**: Objetivo de aprendizagem (código BNCC Computação + habilidade) → Conceito em uma frase → Idade e tempo → Materiais (lista + quais folhas recortar) → Preparação (5 min) → Roteiro em 3 blocos (Aquecimento corporal, Atividade com peças recortáveis, Fechamento/reflexão) → Perguntas-chave → Variações (mais fácil/mais difícil) → Como avaliar (indicadores) → Adaptação inclusiva → Conexões interdisciplinares → Folhas do aluno e recortes.

---

## 5. Downloads (ver `research/fontes-pdf/intl/INDEX.md`)

30 PDFs, 77 MB, cada um em diretório próprio: CS Unplugged classic (EN 2015 e PT-BR 2011), 20 impressos do CS Unplugged novo, 2 PDFs KIBO/DevTech, Thinkersmith (figurinhas) e SciGirls, Bebras AMT 2015, Google BIA EN (2023), Seja Incrível PT-BR (currículo e dicas). Não baixados por exigirem login ou terem sido retirados: Barefoot, Teach Computing, Code.org (PDFs 404), CAS Community.
