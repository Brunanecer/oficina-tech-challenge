Fase 2 — Tech Challenge Oficina Tech



Baseline técnico

\- Docker sobe corretamente (API + Postgres)

\- Pytest não está disponível no container (dependência de dev não instalada)

\- Estado atual registrado antes da refatoração



Arquitetura

\- \[ ] Arquitetura Clean / Hexagonal aplicada

\- \[ ] Domínio independente de frameworks

\- \[ ] Casos de uso isolados na camada application



Funcionalidades obrigatórias

\- \[ ] Abrir Ordem de Serviço

\- \[ ] Consultar status da Ordem de Serviço

\- \[ ] Aprovar orçamento da OS

\- \[ ] Listar Ordens de Serviço com ordenação por status e data

\- \[ ] Exclusão lógica de Ordens de Serviço

\- \[ ] Atualização de status via integração externa (email ou similar)



Persistência e Infra

\- \[ ] Repositórios via interfaces (ports)

\- \[ ] Unit of Work implementado

\- \[ ] PostgreSQL funcionando



Testes

\- \[ ] Testes unitários de domínio

\- \[ ] Testes unitários de casos de uso

\- \[ ] Cobertura dos fluxos críticos



Documentação

\- \[ ] README atualizado

\- \[ ] Instruções para rodar o projeto

\- \[ ] Instruções para rodar testes



