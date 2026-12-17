## Sobre

Projeto de Extensão desenvolvido e realizado com os integrantes da Liga Acadêmica de Programação e Tecnologia em Saúde, em parceria com o Coletivo Preta Velha, organização voluntária localizada no bairro
Santa Tereza, em Porto Alegre.

## Tech Stack

- Frontend: React, Vite e Node.js 26
- Backend: Python 3.13, FastAPI e Uvicorn
- Banco de dados: PostgreSQL 18
- Containers: Docker Compose

### Ambiente local

Crie o arquivo de variáveis de ambiente e inicie os serviços:

1. Copie o `.env.example` e renomeie para `.env`.
2. Defina também as credenciais iniciais do Administrador:

```dotenv
ADMIN_NAME=Administrador geral
ADMIN_EMAIL=admin@coletivo.org
ADMIN_PASSWORD=troque-por-uma-senha-forte
COOKIE_SECURE=false
```

A senha deve ter pelo menos 10 caracteres. Não use esses valores de exemplo em
produção; configure `COOKIE_SECURE=true` quando o sistema estiver servido por HTTPS.

```powershell
docker compose up --build
```

- Frontend: http://localhost:5173
- API e documentação: http://localhost:8000/docs
- Saúde da API: http://localhost:8000/api/health
- PostgreSQL: localhost:5432

O Compose monta o código do frontend e do backend nos containers e mantém os
dados do PostgreSQL em um volume local.

O backend está organizado por funcionalidade em `backend/app/features/`, com
camadas de `router`, `controller`, `service`, `repository` e `schemas`. O frontend
segue a mesma organização por domínio em `frontend/src/features/`; rotas e layout
ficam em `app/`, e componentes/API compartilhados em `shared/`. As permissões
iniciais de Professor e Voluntário são adicionadas na primeira execução e as alterações
feitas pelo Administrador do sistema ficam persistidas no PostgreSQL. O Administrador
do sistema pode criar outros Administradores do sistema ou do coletivo; o Administrador
do coletivo gerencia apenas contas de Professor/Voluntário e pacientes. Somente o
Administrador do sistema altera a matriz de permissões.

## A organização

## Coordenadores

- Prof. Dr. Luciano Bloomberg
- Profª. Drª. Ana Winck

## Contato

E-mail: liprog@ufcspa.edu.br

Instagram: @liprog.ufcspa

## License

Copyright © 2026. All rights reserved.

This repository is publicly available for transparency and academic reference. Unauthorized use, reproduction, modification, and distribution are prohibited.

See the [LICENSE](./LICENSE) file for more information.
