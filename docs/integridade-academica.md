# Integridade acadêmica e respeito institucional

[🏠 Início](../README.md) · [🧭 Comece aqui](../00-start-here/README.md) · [Aviso de independência](../DISCLAIMER.md) · [Contribuir](../CONTRIBUTING.md) · [Disciplinas do MBA](../disciplinas-mba/README.md)

> O AAI HUB nasce de uma experiência acadêmica, mas não pretende reproduzi-la. Pretende ampliá-la por meio da colaboração, da pesquisa, da experimentação e do compartilhamento responsável do conhecimento.

Este documento consolida as regras de autoria, citação, compartilhamento, respeito institucional e prevenção ao plágio. Ele vale para todo o repositório e prevalece sobre qualquer outro guia interno em caso de dúvida.

## 1. Princípios

1. **A FGV é a referência de formação acadêmica.** Disciplinas, professores, metodologia, avaliações, cronogramas e o ambiente virtual de aprendizagem pertencem à instituição. **As informações oficiais da FGV e de seus professores sempre prevalecem** sobre qualquer registro deste repositório.
2. **O AAI HUB é complementar.** Não substitui, reproduz, replica nem concorre com o ambiente acadêmico oficial.
3. **Autoria é sagrada.** Todo conteúdo tem autor identificável. O que é dos estudantes é escrito com as próprias palavras; o que é de terceiros é citado e, preferencialmente, apenas referenciado por link.
4. **Link, não cópia.** Para materiais externos, mesmo de acesso aberto, apontamos para a fonte original. Acesso gratuito não implica direito de redistribuição.
5. **Dados responsáveis.** Nada de dados pessoais, informações policiais restritas, investigações, laudos ou documentos internos (ver [SECURITY.md](../SECURITY.md)).

## 2. As quatro naturezas de conteúdo

Todo conteúdo do repositório pertence a **uma** destas categorias. A categoria deve ficar evidente no próprio arquivo, pelo selo indicado.

| Selo | Natureza | O que é | Onde fica | Regra |
|:-:|---|---|---|---|
| 🏛️ | **Oficial da instituição** | Ementas, aulas, slides, apostilas, gravações, avaliações, critérios e cronogramas da FGV e dos professores | **No ambiente oficial da FGV.** Aqui, no máximo, uma indicação de onde consultar | Nunca reproduzir sem autorização expressa. Em caso de divergência, o oficial prevalece |
| ✍️ | **Autoral dos estudantes** | Tópicos abordados (em palavras próprias), anotações, resumos, dúvidas, lembretes de atividades | `acompanhamento/` de cada disciplina | Produção intelectual própria, assinada, sem transcrição de material protegido |
| 📚 | **Complementar externo** | Livros, cursos, artigos, vídeos e documentação de terceiros | [Catálogo central](../catalogo/README.md) e [biblioteca temática](../04-biblioteca/README.md) | Referenciar por link, com autoria, acesso e licença verificados |
| 🧪 | **Experimentação independente** | Laboratórios, notebooks, códigos, projetos e provas de conceito | [Laboratórios](../06-laboratorios/README.md) e [projetos](../08-projetos-colaborativos/README.md) | Autorais ou de fontes com licença compatível; dados sintéticos ou públicos agregados |

Sugestões de estudo complementar (📚) nunca devem ser apresentadas como conteúdo ministrado em aula (🏛️/✍️). Os tópicos efetivamente abordados ficam registrados separadamente, em `topicos-abordados.md`.

## 3. Política de compartilhamento

| Conteúdo | Política |
|---|---|
| Tópicos abordados nas aulas (em palavras próprias) | ✅ Permitido |
| Anotações próprias dos estudantes | ✅ Permitido |
| Resumos autorais | ✅ Permitido |
| Cronogramas e lembretes de entregas, **somente após confirmação no ambiente oficial** | ✅ Permitido |
| Links para materiais oficiais (sem copiar o conteúdo) | ✅ Permitido |
| Links para livros e artigos de acesso aberto | ✅ Permitido |
| Códigos e notebooks autorais | ✅ Permitido |
| Exercícios complementares autorais | ✅ Permitido |
| Slides dos professores | ⚠️ Somente mediante autorização |
| Apostilas institucionais | ⚠️ Somente mediante autorização |
| Gravações das aulas | ⚠️ Somente mediante autorização |
| Reprodução integral de avaliações | ⚠️ Somente mediante autorização |
| Respostas de avaliações individuais em andamento | ⛔ Não permitido |
| Plágio acadêmico | ⛔ Não permitido |
| Livros ou materiais obtidos ilegalmente | ⛔ Não permitido |
| Informações policiais restritas ou dados pessoais | ⛔ Não permitido |

Autorizações devem ser **expressas e registradas** (quem autorizou, quando, para qual material) na descrição do PR que inclui o material. Na dúvida, não publique e pergunte ao mantenedor.

## 4. Autoria e citação

- **Assine** resumos e anotações (nome ou apelido no cabeçalho do arquivo). Contribuições coletivas listam todos os autores.
- **Cite** qualquer ideia, definição, figura ou trecho de terceiros: autor, título, ano e link. Ex.: *Wickham, H.; Çetinkaya-Rundel, M.; Grolemund, G. R for Data Science, 2ª ed. Disponível em: https://r4ds.hadley.nz/*.
- **Citações literais** devem ser curtas, entre aspas e com fonte. Prefira parafrasear e referenciar.
- **Falas de professores** em aula: registre a ideia com suas palavras e atribua ("conforme discutido em aula"). Não transcreva aulas.
- **Ferramentas de IA** usadas para redigir ou revisar devem ser declaradas no próprio arquivo. O conteúdo continua sob responsabilidade do autor, que deve verificar fatos e fontes.

## 5. Prevenção ao plágio e respeito às avaliações

- Resumos são **sínteses com as próprias palavras**, não reescritas superficiais de slides ou apostilas.
- **Não publique** respostas, soluções ou códigos de **avaliações individuais em andamento**, nem enunciados completos de avaliações sem autorização.
- Discussões sobre atividades avaliativas se limitam a conceitos, dúvidas gerais e referências, sem entregar soluções.
- Exercícios complementares devem ser autorais ou de fontes com licença que permita o uso, com atribuição.
- Revisores de PR devem recusar conteúdo que pareça transcrição de material institucional ou solução de avaliação em andamento.

## 6. Checklist antes de publicar

- [ ] O selo de natureza (🏛️ ✍️ 📚 🧪) está correto e visível?
- [ ] O texto é meu (ou nosso) e está assinado?
- [ ] Toda ideia de terceiros está citada com link para a fonte original?
- [ ] Não há slides, apostilas, gravações, avaliações ou trechos extensos de material protegido?
- [ ] Não há respostas de avaliações em andamento?
- [ ] Datas e prazos, se houver, foram confirmados no ambiente oficial?
- [ ] Não há dados pessoais, restritos ou credenciais?

## 7. Correções e remoções

Qualquer pessoa pode pedir a correção ou remoção de conteúdo por Issue ("Corrigir conteúdo") ou pelo canal privado do mantenedor. Pedidos de titulares de direitos, da instituição ou de professores são atendidos **com prioridade e sem necessidade de justificativa**.
