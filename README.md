# Traffic Analyzer

Aplicação para **captura e análise básica de tráfego de rede**, desenvolvida em Python com uso da biblioteca **Scapy** e executada em ambiente conteinerizado com **Docker**. O projeto tem caráter **acadêmico e educacional**, com foco na compreensão prática de conceitos de redes de computadores.

---

## 📌 Objetivo do Projeto

Desenvolver uma aplicação capaz de:

* Capturar pacotes de uma interface de rede;
* Extrair informações relevantes dos pacotes capturados;
* Armazenar os dados em um banco de dados;
* Gerar estatísticas básicas de tráfego de rede;
* Executar de forma portátil e reproduzível por meio de Docker.

---

## 🧰 Tecnologias Utilizadas

* **Python 3** – Linguagem principal da aplicação;
* **Scapy** – Biblioteca para captura e manipulação de pacotes de rede;
* **SQLite** – Banco de dados relacional leve para armazenamento dos pacotes;
* **Docker** – Conteinerização da aplicação;
* **WSL 2 (Ubuntu)** – Ambiente Linux utilizado em conjunto com Windows 10;
* **Git/GitHub** – Controle de versão e hospedagem do código-fonte.

---

## 🏗️ Estrutura do Projeto

```
traffic-analyzer/
├── app.py            # Script principal de captura de pacotes
├── database.py       # Módulo de acesso ao banco de dados
├── report.py         # Geração de estatísticas e relatório
├── Dockerfile        # Definição da imagem Docker
├── requirements.txt  # Dependências Python
├── README.md         # Documentação do projeto
└── .gitignore        # Arquivos ignorados pelo Git
```

---

## ⚙️ Funcionamento Geral

1. O script `app.py` captura pacotes da interface de rede utilizando o Scapy;
2. Para cada pacote IP capturado, são extraídos:

   * Endereço IP de origem;
   * Endereço IP de destino;
   * Protocolo (TCP, UDP, ICMP);
   * Tamanho do pacote;
3. Os dados são armazenados em um banco SQLite (`traffic.db`);
4. O script `report.py` consulta o banco e gera estatísticas básicas do tráfego.

---

## ▶️ Como Executar o Projeto

### 1️⃣ Construir a imagem Docker

```bash
docker build -t traffic-analyzer .
```

---

### 2️⃣ Executar a captura de pacotes

```bash
docker run --rm \
  --net=host \
  --cap-add=NET_ADMIN \
  --cap-add=NET_RAW \
  -v ~/traffic-analyzer-data:/data \
  traffic-analyzer python app.py
```

> ⚠️ A captura requer permissões especiais para acesso à interface de rede.

---

### 3️⃣ Gerar o relatório de tráfego

```bash
docker run --rm \
  -v ~/traffic-analyzer-data:/data \
  traffic-analyzer python report.py
```

Exemplo de saída:

```
===== Estatísticas de Tráfego =====
Total de pacotes capturados: 350
Pacotes por protocolo: {'TCP': 350}
Top 5 IPs de origem: [('192.168.65.1', 180), ('192.168.65.7', 170)]
Top 5 IPs de destino: [('192.168.65.7', 180), ('192.168.65.1', 170)]
```

---

## 🗄️ Armazenamento de Dados

* Os pacotes são armazenados em um banco **SQLite**;
* O arquivo `traffic.db` é persistido em um volume Docker;
* O banco **não é versionado** no GitHub, conforme boas práticas.

---

## ⚠️ Limitações

* A aplicação captura apenas pacotes da rede à qual o host está conectado;
* Não realiza inspeção profunda do payload;
* Não implementa filtros avançados de captura;
* Não é indicada para ambientes de alto tráfego.

---

## 🎓 Contexto Acadêmico

Este projeto foi desenvolvido com fins educacionais, visando a aplicação prática de conceitos de:

* Redes de Computadores;
* Protocolos de comunicação;
* Captura e análise de pacotes;
* Conteinerização de aplicações.

---

## 👤 Autor

**André Vinícius Lopes**
GitHub: [https://github.com/Andrews-X3](https://github.com/Andrews-X3)

---

## 📄 Licença

Este projeto é destinado exclusivamente para fins educacionais.
