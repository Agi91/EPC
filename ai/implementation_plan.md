# AI Project Intelligence Platform - Implementation Plan

Detailed design and tracking roadmap for the AI Layer of the Enterprise-grade AI Project Intelligence Platform.

## Roadmap Status

- [x] ✅ **Step 1: AI Foundation & Project Bootstrap** (Completed)
- [x] ✅ **Step 2: Document Processing Module** (Completed)
- [x] ✅ **Step 3.1: Knowledge Engine (Embeddings)** (Completed)
- [x] ✅ **Step 3.2: Knowledge Engine (Qdrant & Vector Store)** (Completed)
- [x] ✅ **Step 3.3: Knowledge Engine (Retriever, Citation Engine & Reranker)** (Completed)
- [x] ✅ **Step 4: AI Agents & EPC Compliance Engine** (Completed)
- [ ] ⏳ **Step 5: Schedule/Cost Risk Prediction & Simulation** (Pending)

---

## Step 4: AI Agents & EPC Compliance Engine Details

### Files Created
- [ai_agents/models.py](file:///d:/EC%28hct%29/ai/ai_agents/models.py) - Strongly-typed Pydantic schemas representing request payloads, session logs, token usage statistics, and AI response packages.
- [ai_agents/llm/exceptions.py](file:///d:/EC%28hct%29/ai/ai_agents/llm/exceptions.py) - Exceptions (`LLMError`, `GroqError`).
- [ai_agents/llm/interfaces.py](file:///d:/EC%28hct%29/ai/ai_agents/llm/interfaces.py) - Interface for LLM clients.
- [ai_agents/llm/groq_client.py](file:///d:/EC%28hct%29/ai/ai_agents/llm/groq_client.py) - Groq API client wrapping Llama3 chat completions, retries, and token extractions.
- [ai_agents/llm/llm_factory.py](file:///d:/EC%28hct%29/ai/ai_agents/llm/llm_factory.py) - Factory pattern supporting routing to Groq, OpenAI, Gemini, Claude, and Ollama clients.
- [ai_agents/llm/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/llm/__init__.py) - Package initialization.
- [ai_agents/prompt_manager/interfaces.py](file:///d:/EC%28hct%29/ai/ai_agents/prompt_manager/interfaces.py) - Interfaces for prompt loaders and builders.
- [ai_agents/prompt_manager/system_prompts.py](file:///d:/EC%28hct%29/ai/ai_agents/prompt_manager/system_prompts.py) - System instruction sets for compliance audits, schedule delays, and default tasks.
- [ai_agents/prompt_manager/prompt_loader.py](file:///d:/EC%28hct%29/ai/ai_agents/prompt_manager/prompt_loader.py) - Loader reading prompt txt templates from `ai/prompts/` with system fallbacks.
- [ai_agents/prompt_manager/prompt_builder.py](file:///d:/EC%28hct%29/ai/ai_agents/prompt_manager/prompt_builder.py) - Combines instructions, histories, reference vectors, and user queries.
- [ai_agents/prompt_manager/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/prompt_manager/__init__.py) - Package initialization.
- [ai_agents/memory/interfaces.py](file:///d:/EC%28hct%29/ai/ai_agents/memory/interfaces.py) - Interfaces for memory stores and session registries.
- [ai_agents/memory/conversation_memory.py](file:///d:/EC%28hct%29/ai/ai_agents/memory/conversation_memory.py) - Sliding window memory capping history size by index.
- [ai_agents/memory/session_manager.py](file:///d:/EC%28hct%29/ai/ai_agents/memory/session_manager.py) - Multi-session memory tracking directory isolated by session IDs.
- [ai_agents/memory/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/memory/__init__.py) - Package initialization.
- [ai_agents/context_builder/interfaces.py](file:///d:/EC%28hct%29/ai/ai_agents/context_builder/interfaces.py) - Interfaces for context aggregation.
- [ai_agents/context_builder/context_formatter.py](file:///d:/EC%28hct%29/ai/ai_agents/context_builder/context_formatter.py) - Formats search chunks with pages, files, and scores.
- [ai_agents/context_builder/context_builder.py](file:///d:/EC%28hct%29/ai/ai_agents/context_builder/context_builder.py) - Merges context reference lists checking total length constraints.
- [ai_agents/context_builder/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/context_builder/__init__.py) - Package initialization.
- [ai_agents/query_classifier/query_types.py](file:///d:/EC%28hct%29/ai/ai_agents/query_classifier/query_types.py) - Enum of project query categories.
- [ai_agents/query_classifier/classifier.py](file:///d:/EC%28hct%29/ai/ai_agents/query_classifier/classifier.py) - Parses user queries using rules to categorize domains.
- [ai_agents/query_classifier/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/query_classifier/__init__.py) - Package initialization.
- [ai_agents/orchestrator/exceptions.py](file:///d:/EC%28hct%29/ai/ai_agents/orchestrator/exceptions.py) - Exception (`OrchestratorError`).
- [ai_agents/orchestrator/interfaces.py](file:///d:/EC%28hct%29/ai/ai_agents/orchestrator/interfaces.py) - Orchestrator facade interface.
- [ai_agents/orchestrator/ai_orchestrator.py](file:///d:/EC%28hct%29/ai/ai_agents/orchestrator/ai_orchestrator.py) - Executes end-to-end orchestration pipeline.
- [ai_agents/orchestrator/pipeline.py](file:///d:/EC%28hct%29/ai/ai_agents/orchestrator/pipeline.py) - Bootstrap helper initializing pre-configured orchestrators.
- [ai_agents/orchestrator/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/orchestrator/__init__.py) - Package initialization.
- [ai_agents/\_\_init\_\_.py](file:///d:/EC%28hct%29/ai/ai_agents/__init__.py) - Top-level imports exposure.
- [tests/test_agents.py](file:///d:/EC%28hct%29/ai/tests/test_agents.py) - Test suite mocking Groq completions and verifying classification, session queues, builders, and orchestrators.

### Architecture Decisions
1. **Isolated Layer Orchestration**: Orchestrator never speaks directly to raw databases or PDF readers. It delegates vector generations to `EmbeddingService` and retrievals to `SearchService`.
2. **Factory Routing**: Supported OpenAI, Google Gemini, Anthropic Claude, and local Ollama integrations using `LLMFactory`, routing default pipelines to `GroqClient`.
3. **Decoupled System Prompts**: Kept prompt templates out of business code. The prompt manager loads templates dynamically from `ai/prompts/` and falls back to a central prompt repository dictionary.
4. **Sliding Memory Truncation**: Conversation memory implements caps based on central configurations (`MEMORY_WINDOW`) to prevent history logs from swelling context sizes.

### Verification Plan
- **Automated Tests**: Pytest checks verified rule classifiers, session isolations, formatting caps, prompt assembly, mock LLM generation choices, and pipeline exceptions.
