# RedHammer Raspberry - Banco local com Python

Este projeto transforma o site da equipe RedHammer em uma aplicação local para Raspberry Pi.

O site envia os dados para um servidor Python/Flask, e o Flask salva tudo em um banco SQLite local.

## Estrutura

```text
redhammer_raspberry/
├── app.py
├── requirements.txt
├── schema.sql
├── ver_banco.py
├── setup_raspberry.sh
├── redhammer.service
├── data/
│   └── redhammer.db        # criado automaticamente
└── static/
    └── index.html
```

## Caminhos usados pelo site

O JavaScript do site envia os dados para:

```text
POST /api/salvar
```

O site carrega os últimos dados salvos por:

```text
GET /api/carregar
```

Também existe uma rota para exportar todos os registros salvos:

```text
GET /api/exportar
```

## Como rodar na Raspberry Pi

Copie a pasta `redhammer_raspberry` para a Raspberry.

Entre na pasta:

```bash
cd redhammer_raspberry
```

Dê permissão no instalador:

```bash
chmod +x setup_raspberry.sh
```

Rode a instalação:

```bash
./setup_raspberry.sh
```

Inicie o site:

```bash
source venv/bin/activate
python app.py
```

Descubra o IP da Raspberry:

```bash
hostname -I
```

No computador ou celular conectado no mesmo Wi-Fi, abra:

```text
http://IP_DA_RASPBERRY:5000
```

Exemplo:

```text
http://192.168.0.25:5000
```

## Onde fica o banco

O banco local fica em:

```text
data/redhammer.db
```

Ele é criado automaticamente quando você roda:

```bash
python app.py
```

## Como ver se salvou no banco

Rode:

```bash
python ver_banco.py
```

Ou abra o SQLite:

```bash
sqlite3 data/redhammer.db
```

Depois rode:

```sql
.tables
SELECT id, criado_em, length(conteudo) FROM site_snapshots ORDER BY id DESC LIMIT 10;
.exit
```

## Como iniciar automaticamente quando ligar a Raspberry

Edite o arquivo `redhammer.service` se o usuário ou caminho forem diferentes.

Copie o serviço:

```bash
sudo cp redhammer.service /etc/systemd/system/redhammer.service
```

Recarregue o systemd:

```bash
sudo systemctl daemon-reload
```

Ative para iniciar com a Raspberry:

```bash
sudo systemctl enable redhammer
```

Inicie agora:

```bash
sudo systemctl start redhammer
```

Verifique:

```bash
sudo systemctl status redhammer
```

## Observação importante

Este modelo salva o estado atual do site em snapshots. Isso é simples e funciona bem para uso local da equipe.

Se depois vocês quiserem relatórios mais avançados, dá para evoluir o banco para tabelas separadas, como:

- ideias
- diario
- tarefas
- especialistas
- testes_robo
- fotos
