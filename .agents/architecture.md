# Organização da arquitetura e do código

Este documento registra a convenção inicial para organizar o código do sistema.
Ele separa a arquitetura do sistema em execução da organização interna dos
arquivos e módulos.

## Convenção recomendada

Organizar o backend e o frontend por funcionalidade, mantendo camadas leves
dentro de cada módulo. O backend é um monólito modular: os módulos fazem parte
da mesma aplicação e implantação, mas cada um mantém responsabilidades claras.

## Backend

Estrutura inicial sugerida:

```text
backend/app/
  main.py
  core/                  # configurações e preocupações transversais
  db/                    # conexão e configuração do banco
  features/
    patients/
      router.py
      schemas.py
      service.py
      repository.py
    attendance/
      router.py
      schemas.py
      service.py
      repository.py
    activities/
    meals/
    events/
    accounts/
```

Responsabilidades:

- `router.py`: recebe e responde a requisições HTTP; encaminha o trabalho para
  os serviços da funcionalidade.
- `schemas.py`: valida os dados de entrada e define os formatos de resposta da
  API.
- `service.py`: implementa casos de uso e regras da aplicação, como registrar
  uma presença ou corrigir um lançamento.
- `repository.py`: criar quando consultas ou operações de persistência
  justificarem uma camada própria; não criar um repositório genérico para cada
  operação CRUD por obrigação.

Manter as rotas focadas em HTTP e validação de entrada. Regras de negócio não
devem ficar espalhadas pelas rotas. Restrições importantes de integridade também
devem ser protegidas pelo banco quando possível. Por exemplo, a presença de uma
pessoa não deve se repetir na mesma sessão.

## Frontend

Estrutura inicial sugerida:

```text
frontend/src/
  app/                   # inicialização, rotas e layout geral
  features/
    patients/
      pages/
      components/
      api/
    attendance/
    activities/
    meals/
    events/
  shared/                # componentes e utilitários realmente compartilhados
```

Manter páginas, componentes e chamadas de API específicos dentro da
funcionalidade correspondente. Usar `shared/` apenas para itens usados por mais
de uma funcionalidade.

## Direção das dependências

O fluxo padrão é:

```text
React -> rota FastAPI -> serviço/caso de uso -> acesso a dados -> PostgreSQL
```

Uma rota não deve conter a regra completa de um caso de uso. Um serviço não deve
depender de detalhes HTTP.
