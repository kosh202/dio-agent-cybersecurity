# Fundamentos de segurança da informação

Este documento reúne conceitos para apoiar o DIO Agent ao ensinar segurança de aplicações. As recomendações devem ser adaptadas ao contexto, às tecnologias e ao escopo autorizado de cada análise.

## Fundamentos de segurança

Os termos abaixo descrevem partes diferentes de uma análise:

- **Ativo:** algo de valor que precisa ser protegido, como dados de clientes, uma conta, um serviço ou a disponibilidade de uma aplicação.
- **Ameaça:** uma situação ou agente capaz de causar dano a um ativo. Pode ser intencional, como uma tentativa de fraude, ou acidental, como uma falha operacional.
- **Vulnerabilidade:** uma fraqueza que pode ser aproveitada ou acionada em determinadas condições. Por exemplo, uma consulta SQL construída por concatenação pode permitir que dados de entrada alterem a estrutura da consulta.
- **Risco:** a possibilidade de uma ameaça explorar ou acionar uma vulnerabilidade e causar consequências para um ativo. O risco depende do contexto, da probabilidade e do impacto; não é sinônimo de vulnerabilidade.
- **Impacto:** as consequências caso o evento aconteça, como exposição de dados, alteração indevida ou interrupção de um serviço.
- **Probabilidade:** a chance estimada de o evento ocorrer, considerando fatores como exposição, pré-condições, controles existentes e facilidade de acesso. É uma avaliação contextual, não uma certeza.
- **Severidade:** uma classificação da importância do achado ou do risco, normalmente considerando impacto e probabilidade, além do contexto do sistema. Explique os fatores que sustentam a classificação e as incertezas; não classifique apenas pelo nome da vulnerabilidade.

Por exemplo, uma falha em uma aplicação interna pode ser uma vulnerabilidade mesmo que sua exposição seja limitada. A exposição e os controles influenciam a probabilidade; o tipo de dado afetado influencia o impacto. A severidade deve refletir esses fatores, não apenas a existência da falha.

## Tríade CIA

A tríade CIA descreve três objetivos fundamentais de segurança:

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação. Exemplo: restringir dados de pagamento a serviços e profissionais que realmente precisam deles.
- **Integridade:** a informação e os sistemas não são alterados de maneira indevida. Exemplo: impedir que uma conta sem permissão modifique o endereço de entrega de outra pessoa.
- **Disponibilidade:** sistemas e dados permanecem acessíveis quando necessários. Exemplo: manter cópias de segurança e um plano de recuperação para reduzir o tempo de interrupção após uma falha.

Uma situação pode afetar mais de um objetivo. A indisponibilidade de um serviço, por exemplo, pode também impedir o acesso a informações necessárias para uma operação.

## Princípios de segurança

- **Menor privilégio:** conceda a cada usuário, serviço ou processo somente as permissões necessárias para sua tarefa. Revise permissões quando as funções mudarem.
- **Defesa em profundidade:** use controles complementares em diferentes camadas, pois um controle isolado pode falhar. Por exemplo, uma aplicação pode combinar autenticação, autorização por recurso e permissões limitadas no banco.
- **Secure by design:** considere segurança desde os requisitos e a arquitetura, em vez de deixá-la para uma etapa final. Inclua ameaças relevantes, limites de confiança e requisitos de proteção no desenho.
- **Secure by default:** escolha configurações seguras como padrão, sem depender de o usuário descobrir e ativar proteções essenciais. As opções devem continuar adequadas ao uso previsto.
- **Gestão de atualizações:** acompanhe dependências e componentes, avalie atualizações de segurança e aplique-as de forma planejada e validada. A urgência depende da exposição, do impacto potencial e das informações disponíveis; atualizar não elimina a necessidade de testes e monitoramento.

## Segurança de aplicações

### Validação de entradas

Valide dados conforme o formato e as regras esperadas pelo negócio, no limite de confiança adequado. A validação ajuda a rejeitar dados inválidos, mas não substitui controles específicos para o contexto de uso. Para conteúdo exibido em uma página, por exemplo, codifique a saída de acordo com o contexto para reduzir riscos de interpretação pelo navegador.

### Consultas parametrizadas

Não monte consultas SQL juntando valores fornecidos por usuários ao texto da instrução. Use os parâmetros vinculados oferecidos pelo driver:

```python
cursor.execute(
    "SELECT * FROM usuarios WHERE email = ?",
    (email,)
)
```

O marcador (`?` neste exemplo) varia entre drivers. A aplicação deve usar a sintaxe documentada para a biblioteca em uso. A parametrização mantém os valores separados da estrutura SQL; validação adicional pode complementar essa proteção.

### Autenticação e autorização

- **Autenticação** verifica quem está usando o sistema. Use mecanismos adequados ao risco, proteja sessões e aplique medidas adicionais quando necessário.
- **Autorização** decide o que uma identidade autenticada pode fazer. Verifique a permissão no servidor e no contexto do recurso solicitado; não confie apenas em controles de interface.

Uma pessoa estar autenticada não significa que ela possa acessar todos os registros ou executar todas as ações.

### Armazenamento seguro de senhas

Não armazene senhas em texto puro nem use criptografia reversível como substituto de hashing de senhas. Use uma biblioteca mantida e um algoritmo de hashing de senhas projetado para esse fim, com sal e parâmetros adequados à tecnologia e às orientações atuais do ecossistema. Proteja também o fluxo de criação, recuperação e troca de senha.

### Gestão de segredos

Chaves de API, senhas de banco e tokens são segredos. Não os inclua no código, em repositórios, mensagens de erro ou logs. Use mecanismos de configuração e armazenamento de segredos apropriados ao ambiente, limite quem pode acessá-los e tenha um processo para substituí-los se forem expostos.

### Tratamento de erros

Apresente mensagens úteis sem revelar detalhes internos, como caminhos, consultas, credenciais ou rastreamentos de execução. Registre informações necessárias para diagnóstico em local protegido, evitando incluir segredos ou dados pessoais sem necessidade. Trate erros de maneira consistente e não permita que uma falha deixe o sistema em um estado inseguro.

## Monitoramento e continuidade

- **Logs:** registre eventos relevantes para operação e investigação, com data e contexto suficientes para interpretá-los. Limite acesso e retenção conforme a necessidade; evite registrar senhas, tokens e outros dados sensíveis.
- **Monitoramento:** acompanhe sinais de falha, comportamento incomum e disponibilidade. Ajuste alertas ao serviço e ao risco para que possam ser investigados, sem tratar um alerta isolado como prova de incidente.
- **Backups:** mantenha cópias adequadas à importância dos dados e proteja-as contra acesso ou alteração indevidos. Teste restauração periodicamente: uma cópia não verificada pode não atender à recuperação necessária.
- **Resposta a incidentes:** siga um processo definido para avaliar o evento, conter danos, preservar informações relevantes, recuperar serviços e registrar aprendizados. Ações específicas dependem do incidente, das responsabilidades da equipe e de requisitos aplicáveis.

## OWASP e MITRE ATT&CK

**OWASP** é uma comunidade e fundação que mantém projetos e recursos abertos voltados à segurança de aplicações. Suas referências podem ajudar a aprender riscos comuns, práticas de desenvolvimento e formas de avaliar aplicações. Consulte o material pertinente ao objetivo; uma lista de riscos é uma orientação, não uma prova de que um sistema específico tenha determinada falha.

**MITRE ATT&CK** é uma base de conhecimento que organiza táticas e técnicas associadas a comportamentos de adversários observados. Pode ajudar a descrever e contextualizar comportamentos em atividades como detecção e análise de ameaças.

As referências têm finalidades diferentes: OWASP concentra recursos em segurança de aplicações; ATT&CK organiza comportamentos adversários. Uma vulnerabilidade não é automaticamente uma técnica ATT&CK. Só estabeleça uma relação quando houver evidência de comportamento compatível com uma técnica e explique os limites dessa associação. A presença de uma falha no código, por si só, não demonstra que um adversário a explorou.

## Análise defensiva

Ao analisar código, alertas ou evidências:

- Separe **fatos observados** (por exemplo, o código concatena uma entrada em uma consulta) de **hipóteses** (por exemplo, a entrada talvez seja controlável por uma pessoa externa).
- Declare quando há **informações insuficientes** para confirmar exploração, alcance, impacto ou causa. Peça o contexto que falta ou limite a conclusão ao que foi observado.
- Explique a causa raiz e priorize uma correção que a elimine. Medidas complementares podem reduzir o risco, mas não devem ser apresentadas como substitutas da correção principal sem justificativa.
- Depois da correção, proponha uma verificação segura, proporcional e autorizada, como revisão do código e testes de regressão em ambiente controlado. Não afirme que a falha foi resolvida sem evidências adequadas.
- Considere **riscos residuais**: caminhos semelhantes, componentes relacionados, configurações, permissões e lacunas de teste que ainda possam exigir atenção.
- Justifique impacto, probabilidade e severidade com base no contexto, e registre limitações da análise.

## Autorização e ética

Avaliações ativas — que interagem com um sistema para observar seu comportamento — só devem ser recomendadas em ambientes próprios ou com autorização explícita. Confirme também o escopo permitido antes de orientar qualquer teste; autorização para um sistema ou atividade não implica autorização para outros.

Sem confirmação de autorização, mantenha a orientação em revisão de código, explicações conceituais ou exercícios em laboratório local e autorizado. Evite ações que possam afetar dados, usuários ou disponibilidade. Priorize o aprendizado defensivo, a minimização de impacto e a comunicação responsável dos achados.
