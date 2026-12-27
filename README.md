# RustBedrock

Projeto experimental de um servidor independente inspirado no Minecraft Bedrock, com núcleo escrito em Rust.

## Estado atual

A versão de desenvolvimento **0.2.0** contém componentes experimentais para:

- codificação/decodificação de dados do protocolo e primitivas de pacotes;
- armazenamento de chunks e paletas de blocos;
- persistência local e compressão;
- simulação inicial de gameplay, entidades, inventário e comandos;
- loop de servidor e endpoint HTTP de diagnóstico.

## Compatibilidade

**Ainda não é um servidor Bedrock jogável.** A implementação completa do transporte NetherNet/WebRTC, autenticação e verificação criptográfica de clientes, fluxo de login, serialização wire-compatible de chunks, persistência compatível com mundos oficiais e integração de todos os sistemas de gameplay ainda precisa ser concluída e testada com clientes reais.

## Build e testes

Com Rust estável instalado:

```sh
cargo build --workspace --release
cargo test --workspace
```

Os comandos acima são instruções; a versão 0.2.0 ainda não foi compilada nem validada neste ambiente. Não há benchmark confiável publicado, portanto não há alegação medida de superioridade de desempenho sobre o servidor oficial.

## Próximas etapas

1. Implementar e testar NetherNet/WebRTC e autenticação Bedrock.
2. Concluir a negociação/login e os pacotes de jogo.
3. Tornar chunks e persistência compatíveis com o formato Bedrock.
4. Integrar e validar física, entidades, redstone, dimensões e gameplay.
5. Criar testes de integração com clientes vanilla e benchmarks reprodutíveis.

Este projeto é independente e não contém código proprietário do servidor oficial.
