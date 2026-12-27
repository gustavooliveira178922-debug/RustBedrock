# RustBedrock 0.3.0

Projeto experimental de um servidor independente inspirado no Minecraft Bedrock, com núcleo escrito em Rust.

## Versão 0.3.0

Esta versão adiciona métricas Prometheus (`GET /metrics`), consulta de blocos por dimensão, salvamento administrativo protegido por `BEDROCK_RS_ADMIN_TOKEN`, snapshots concorrentes mais seguros e leitura retrocompatível de saves v2.

O pacote de código-fonte está guardado em `archive/` em partes Base64 para que o workflow GitHub Actions consiga reconstruir e anexar o ZIP à Release.

## Compatibilidade

**Ainda não é um servidor Bedrock jogável.** NetherNet/WebRTC real, autenticação criptográfica, login Bedrock, serialização de chunks compatível e integração completa de gameplay continuam pendentes. O endpoint de negociação continua fail-closed com HTTP 501; nenhuma sessão Bedrock é criada.

## Build e testes

Com Rust estável e Cargo:

```sh
cargo test --workspace
cargo run --release -p bedrock-server -- --config config.toml
```

Não há benchmark comparativo validado; portanto não é feita alegação de desempenho superior ao servidor oficial.

## Criar a GitHub Release

Depois que os arquivos estiverem no branch `main`, abra **Actions → Release → Run workflow**, mantenha a versão `0.3.0` e execute. O workflow testa o workspace, reconstruirá o ZIP, calculará SHA-256, criará a tag `v0.3.0` e anexará ambos os arquivos à GitHub Release.

A conexão GitHub usada para preparar este repositório não expõe diretamente a criação de Release/asset; por isso o workflow fornece essa etapa pelo próprio GitHub.

Este projeto é independente e não contém código proprietário da Mojang/Microsoft.
