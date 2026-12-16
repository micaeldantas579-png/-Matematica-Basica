# 🧭 Mapa Mestre — Plataforma de Tutoria Universal

## 1. Propósito
Construir uma plataforma educacional que atue como um **professor particular universal**, reduzindo a desigualdade de acesso ao conhecimento. O sistema não entrega respostas prontas: ele identifica lacunas de base, adapta o ensino ao ritmo do estudante e desenvolve raciocínio lógico e pensamento crítico a partir de livros de referência.

---

## 2. Arquitetura em 3 Camadas

1. **Interface (A Sala de Aula):** camada visual (`index.html` via `pywebview` hoje; Web/Mobile no futuro). Exibe questões, feedbacks e botões sem conter regras da matéria.
2. **Motor Pedagógico (O Professor):** lógica universal em Python responsável pela **Escada de 3 Dicas**, **Placar Honesto**, **Revisão Espaçada** e **Detector de Lacunas**.
3. **Biblioteca de Conhecimento (Os Cartuchos):** módulos isolados por disciplina contendo geradores de questões, erros clássicos e explicações baseadas nos livros.

### Estrutura de Pastas Alvo
```text
plataforma-tutor/
├── app.py                 # Ponto de entrada
├── motor/                 # Camada 2: Motor pedagógico universal
│   ├── pedagogo.py        # Escada de 3 dicas, placar honesto e revisão
│   ├── lacunas.py         # Leitura de pré-requisitos e desvios guiados
│   └── memoria.py         # Persistência (JSON -> SQLite/PostgreSQL)
├── trilhas/               # Camada 3: Conteúdo modular por disciplina
│   ├── mapa_trilhas.json  # Grafo de pré-requisitos
│   ├── matematica/
│   ├── programacao/
│   └── economia/
└── interface/             # Camada 1: Interface do estudante
    └── index.html
