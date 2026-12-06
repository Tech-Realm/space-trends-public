# Fine-tuning platforms (watch list)

| platform | kind | what it trains | weights downloadable | our route | source | checked |
|---|---|---|---|---|---|---|
| MLX-LM | local (Apple silicon) | LoRA/DoRA/full on MLX models | yes | llm-finetuning/lora-finetune-mlx (first) | https://github.com/ml-explore/mlx-lm | 2026-12-04 |
| Unsloth | local/rented GPU | QLoRA/LoRA on open LLMs | yes | llm-finetuning/qlora-finetune-4090 | https://github.com/unslothai/unsloth | 2026-12-04 |
| ostris ai-toolkit | local/rented GPU | FLUX/SD LoRAs | yes | image-video-lora/flux-lora-ai-toolkit | https://github.com/ostris/ai-toolkit | 2026-12-04 |
| Tinker (Thinking Machines) | hosted API | LoRA on open-weight models incl. Inkling | adapters | llm-finetuning/inkling-tinker-lora | https://thinkingmachines.ai/tinker/ | 2026-12-04 |
| Together AI fine-tuning | hosted API | LoRA/full on open models | yes | llm-finetuning/hosted-finetune-apis | https://docs.together.ai/docs/fine-tuning-overview | 2026-12-04 |
| OpenAI fine-tuning | hosted API | OpenAI models | no | llm-finetuning/hosted-finetune-apis (last) | https://platform.openai.com/docs/guides/fine-tuning | 2026-12-04 |

## To verify

- Current per-token training prices: read each pricing page on the day of a job; prices are not stored here.
