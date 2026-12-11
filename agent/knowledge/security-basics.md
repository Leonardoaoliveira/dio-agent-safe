# Fundamentos de Segurança da Informação

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados ou acessos não autorizados.

## Ameaça

Uma ameaça representa qualquer agente, evento ou circunstância capaz de explorar uma vulnerabilidade.

## Risco

Risco é a combinação entre:

- **probabilidade** de uma ameaça explorar uma vulnerabilidade;
- **impacto** que essa exploração causaria ao negócio, aos dados ou aos usuários.

Na análise de vulnerabilidades, esses fatores ajudam a classificar a **severidade** (Baixa, Média, Alta ou Crítica) considerando a exposição real do ambiente.

## Princípios de segurança (Tríade CID)

### Confidencialidade

Garantir que apenas pessoas ou sistemas autorizados tenham acesso às informações.

### Integridade

Garantir que informações e sistemas não sejam alterados ou corrompidos indevidamente.

### Disponibilidade

Garantir que sistemas e dados continuem funcionando e acessíveis quando necessário.

## Boas práticas

- manter sistemas e dependências atualizados;
- utilizar autenticação forte e armazenamento seguro de credenciais (hash com salt);
- aplicar o princípio do menor privilégio;
- validar entradas e usar consultas SQL parametrizadas;
- monitorar eventos e revisar logs;
- realizar backups periódicos e testados;
- corrigir vulnerabilidades conhecidas de acordo com o risco.