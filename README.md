# 8aso-g2-hackaton-backend
   Esse é o backend do hackaton-8aso grupo 2.
   Código Backend realizado durante evento FIAP presencial.

## Configuração de execução

Configure CLOUD_SQL_USERNAME, CLOUD_SQL_PASSWORD e CLOUD_SQL_DATABASE_NAME no ambiente do serviço. Para TCP, configure DB_HOST e DB_PORT. Para socket, configure CLOUD_SQL_CONNECTION_NAME. Nunca grave credenciais na imagem ou no repositório. Antes de novo deploy, confira os segredos no ambiente de destino.

A rota /health retorna 200 quando consegue abrir uma conexão e 500 quando está indisponível. O cliente não recebe o texto de exceções do banco.
