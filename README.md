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

```powershell
docker compose up --build
```

- Frontend: http://localhost:5173
- API e documentação: http://localhost:8000/docs
- Saúde da API: http://localhost:8000/api/health
- PostgreSQL: localhost:5432

O Compose monta o código do frontend e do backend nos containers e mantém os
dados do PostgreSQL em um volume local. O endpoint de saúde é apenas um ponto
inicial de exemplo. Toda persistência da aplicação ainda precisa ser implementada.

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
