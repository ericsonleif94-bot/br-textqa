# BR-TextQA (V4.1)

Framework e protocolo de avaliação de qualidade textual em Português Brasileiro (PT-BR) com foco em normalização Unicode NFC, rastreabilidade de *spans* e auditoria determinística de falhas críticas (*Falso Verde*).

## Status do Projeto
* **Versão atual:** V4.1
* **Fase 0 (Governança e Especificação):** Encerrada (`GATE 0` e `G0-F` aprovados com ressalvas — regime de laboratório interno/sintético).
* **Fase 1:** Implementação da suíte de regressão (`qa-v1`) e logging determinístico.

## Escopo Técnico Publicado
* **Normalização e Spans (`F0-01`):** Matriz `REG-01` a `REG-05` (`docs/regression-spec.md`).
* **Taxonomia (`F0-02`):** 16 rótulos em 8 grupos `G1–G8`, onde variação dialetal (`DIALECT`) nunca é erro automático (`docs/taxonomy.md`).
* **Auditoria de Falso Verde (`F0-04`):** Códigos formais `AUD-*` (`docs/audit-codes.md`).
* **Rastreabilidade de Geração (`F0-03`):** Protocolo de captura com carimbo UTC e hash SHA-256 de entrada/saída.

## Política de Dados e Segurança
Este repositório contém **apenas código, especificações e documentação autoral**.
* **Prova cega (60 casos):** mantida estritamente offline sob custódia independente (não publicada para evitar vazamento de gabarito e contaminação de modelos).
* **Datasets de terceiros:** conjuntos externos com licença primária em verificação não são redistribuídos aqui.

## Licença e Contato
Código e documentação autoral sob licença MIT.
* **Autoridade do projeto:** Leif Ericson — `leif.sousa123@gmail.com`
