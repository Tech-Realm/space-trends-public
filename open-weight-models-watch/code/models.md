# Open-weight models worth fine-tuning (watch list)

Only rows verified from the source on the checked date. Licenses: read the model card before client work.

| model | org | license | size | fits our hardware | used in | source | checked |
|---|---|---|---|---|---|---|---|
| Inkling | Thinking Machines Lab | Apache-2.0 | 975B MoE, 41B active, 1M ctx, multimodal input (released 2026-07-15) | no: hosted fine-tune on Tinker only | llm-finetuning/inkling-tinker-lora | https://www.datacamp.com/blog/thinking-machines-inkling | 2026-12-04 |
| Qwen2.5-0.5B-Instruct | Alibaba Qwen | Apache-2.0 | 0.5B dense | yes: Mac MLX and 4090 smoke runs | llm-finetuning smoke tests | https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct | 2026-12-04 |
| FLUX.1-dev | Black Forest Labs | FLUX.1 [dev] non-commercial | 12B image | yes: 4090 with quantization | image-video-lora/flux-lora-ai-toolkit | https://huggingface.co/black-forest-labs/FLUX.1-dev | 2026-12-04 |
| Wan2.1 T2V-1.3B | Wan-Video (Alibaba) | Apache-2.0 | 1.3B video | yes: 4090 at 480p | image-video-lora/wan-video-lora | https://github.com/Wan-Video/Wan2.1 | 2026-12-04 |
| Whisper | OpenAI | MIT | 39M-1.5B speech | yes: Mac (whisper.cpp) and 4090 | voice-models | https://github.com/openai/whisper | 2026-12-04 |
| nomic-embed-text v1.5 | Nomic | Apache-2.0 | 137M embedding | yes: Mac via Ollama | embeddings-rag | https://ollama.com/library/nomic-embed-text | 2026-12-04 |
| bge-small-en-v1.5 | BAAI | MIT | 33M embedding | yes: Mac MPS | embeddings-rag/finetune-embedding-model | https://huggingface.co/BAAI/bge-small-en-v1.5 | 2026-12-04 |

## To verify

- Inkling's smaller sibling: sources disagree (Inkling-Small 276B/12B active, weights "after testing", vs "Inkling 2 Small" 594B/17B active). Check the Thinking Machines model card before planning.
