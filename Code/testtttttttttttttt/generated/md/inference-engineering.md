# Inference Engineering

**Track:** `inference-engineering`
**Type:** role
**Source stats:** 138 content boxes, 94 content edges, 17 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Inference Engineer

Inference engineering is the practice of making generative AI models faster, less expensive, and more reliable to serve in production. It spans the full stack from CUDA kernels and GPU architecture to Kubernetes autoscaling and multi-cloud capacity management…

  - [Inference Engineering](https://www.baseten.co/inference-engineering/digital-download/)
  - [What Is Inference Engineering? The 2026 GPU Cloud Guide](https://www.spheron.network/blog/inference-engineering-guide-2026/)
  - [A Guide to AI Inference Engineering](https://blog.bytebytego.com/p/a-guide-to-ai-inference-engineering)
  - [AI Inference: The Secret to AI's Superpowers](https://www.youtube.com/watch?v=XtT5i0ZeHHE&t=19s)

- **Open vs. Closed Models**
  - Closed models are accessed exclusively through a vendor API; the weights are never released. Open models publish their weights for download and self-hosting. For inference enginee…
  - [AI Engineering: Building Applications with Foundation Models](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)
  - [Open-source Models vs. Closed-Source Models: A Simple Guide](https://koat.ai/blog/open-source-models-vs-closed-source-models-a-simple-guide)
  - [Open-Source vs. Closed LLMs: A Guide](https://hatchworks.com/blog/gen-ai/open-source-vs-closed-llms-guide/)
  - +1 more
- **Inference vs. Training**
  - Training is the process of learning model weights from data. Inference is serving those weights in production to generate outputs. Training runs are compute-intensive batch jobs;…
  - [Language Models Are Few-Shot Learners](https://arxiv.org/abs/2005.14165)
  - [Inference vs Training](https://www.cloudflare.com/learning/ai/inference-vs-training/)
  - [What is Machine Learning Inference?](https://hazelcast.com/glossary/machine-learning-inference/)
  - +1 more
- **Shared vs. Dedicated Inference**
  - Shared inference means sending requests to a public API and paying per token. Dedicated inference means renting GPUs and running your own model server, paying per GPU-hour. Shared…
  - [Dedicated vs shared LLM inference: when reserved capacity makes sense](https://www.freestyle.sh/blog/engineering/dedicated-vs-shared-llm-inference)
  - [Serverless vs. Self-Hosted LLM Inference](https://bentoml.com/llm/llm-inference-basics/serverless-vs-self-hosted-llm-inference)
  - [Self-Hosted LLM: A Practical Guide for DevOps](https://www.plural.sh/blog/self-hosting-large-language-models/)
  - +1 more
- **The Inference Stack** `(layout)`
  - A complete inference system has three layers: runtime, infrastructure, and tooling. The runtime layer optimizes a single model on a single instance using techniques like batching,…

## 2. Neural Networks

A neural network is a layered structure of nodes where each node applies a learned weight matrix and bias to its input. Multiple layers connected in sequence form the foundation for all generative AI models. Inference engineers need a working model of how neu…

  - [Deep Learning](https://www.deeplearningbook.org/)
  - [Deep Learning with Python](https://www.manning.com/books/deep-learning-with-python-second-edition)
  - [What is deep learning?](https://www.ibm.com/think/topics/deep-learning)
  - [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk)

- **Encoder-Decoder Architectures**
  - Neural networks can be organized as encoder-only, decoder-only, or encoder-decoder models. Modern LLMs are decoder-only. Encoder-only models like BERT are used for text embeddings…
  - [Encoder-Decoder Architecture](https://www.skills.google/course_templates/543)
  - [What is an encoder-decoder model?](https://www.ibm.com/think/topics/encoder-decoder-model)
  - [Encoder-decoder architecture: Overview](https://www.youtube.com/watch?v=zbdong_h-x4)
  - +1 more

## 3. Large Language Models

An LLM is a decoder-only transformer with three main components: an embedding layer that converts input tokens to vectors, a stack of transformer blocks that process those vectors, and an output language modeling head that converts the final hidden states int…

  - [Build a Large Language Model From Scratch](https://dl.tehrandata.org/book/Build-a-large-language-models.pdf)
  - [What is a Large Language Model (LLM)?](https://www.cloudflare.com/en-gb/learning/ai/what-is-large-language-model/)
  - [New to LLMs? Start Here](https://towardsdatascience.com/new-to-llms-start-here/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
  - [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

- **Transformer Blocks**
  - Transformer blocks are the repeated hidden layers of an LLM. Each block contains an attention sublayer, a feed-forward neural network sublayer, and normalization layers. The feed-…
  - [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
  - [What Are Transformer Models and How Do They Work?](https://cohere.com/llmu/what-are-transformer-models)
  - [A Simplified Explanation of the Transformer Block](https://medium.com/@akhileshkapse/a-simplified-explanation-of-the-transformer-block-must-read-blog-for-nlp-enthusiasts-12ef240a62ac)
  - +1 more
- **Attention Mechanism**
  - Attention is the mechanism transformers use to relate each token to all previous tokens via query, key, and value projections. During decode, each new token attends to every prior…
  - [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
  - [What is an attention mechanism?](https://www.ibm.com/think/topics/attention-mechanism)
  - [Attention mechanism: Overview](https://www.youtube.com/watch?v=fjJOgb-E41w&t=1s)
  - +1 more
- **KV Cache**
  - The KV cache stores the key and value tensors computed during attention for each previously processed token. Without it, attention would require recomputing every prior token on e…
  - [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
  - [KV Caching Explained: Optimizing Transformer Inference Efficiency](https://huggingface.co/blog/not-lain/kv-caching)
  - [How KV Cache Speeds Up LLMs for Faster AI Models on GPUs](https://www.youtube.com/watch?v=o0gkdZBtwEg)
  - +1 more
- **Mixture of Experts (MoE)**
  - Mixture of Experts models replace dense linear layers with a set of smaller expert matrices, activating only a subset of experts per token via a learned router. A model like Qwen3…
  - [Mixture of Experts Explained](https://huggingface.co/blog/moe)
  - [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538)
  - [What is Mixture of Experts?](https://www.youtube.com/watch?v=sYDlVVyJYn4)
  - +1 more

## 4. Image & Video Models

Image and video models are specialized artificial intelligence architectures designed to process, interpret, and generate visual data. These models utilize techniques like convolutional neural networks (CNNs), transformers, and diffusion processes to analyze…

  - [Understanding AI Image Generation: Models, Tools, and Techniques](https://www.digitalocean.com/community/tutorials/understanding-ai-image-generation-models-tools-and-techniques)
  - [How do AI models generate videos?](https://www.technologyreview.com/2025/09/12/1123562/how-do-ai-models-generate-videos/)
  - [What Are Vision Language Models? How AI Sees & Understands Images](https://www.youtube.com/watch?v=lOD_EE96jhM)
  - [But how do AI images and videos actually work?](https://www.youtube.com/watch?v=iv-5mZ_9CPY)

- **Diffusion Models**
  - Diffusion models generate images by starting from random noise and iteratively denoising it over 30 to 50 steps, guided by a text prompt. Each step runs the denoiser twice, once w…
  - [What are diffusion models?](https://www.ibm.com/think/topics/diffusion-models)
  - [Diffusion Models for AI Image Generation](https://www.youtube.com/watch?v=x2GRE-RzmD8)
  - [How AI Image Generators Work (Stable Diffusion / DALL-E)](https://www.youtube.com/watch?v=1CIpzeNxIhU)
- **Image Generation Architecture**
  - Image generation models are pipelines of multiple components: a text encoder that converts the prompt into conditioning, a denoising model that iteratively refines a latent repres…
  - [Image Generation Guide](https://ai-guide.future.mozilla.org/content/image-models/)
  - [How AI Image Generators Work (Stable Diffusion / Dall-E)](https://www.youtube.com/watch?v=1CIpzeNxIhU)
- **Few-Step Image Generation**
  - Few-step image generation models produce usable images in eight or fewer denoising steps by training the model to collapse the standard 30 to 50 step process into a fraction of th…
  - [Latent Consistency Models: Synthesizing High-Resolution Images with Few-Step Inference](https://arxiv.org/abs/2310.04378)
  - [Few-Step Diffusion Models](https://www.emergentmind.com/topics/few-step-diffusion-model)
- **Video Generation Models**
  - Video generation models extend image generation to three-dimensional latent space, representing width, height, and time simultaneously. They run the same number of denoising steps…
  - [Video Diffusion Models](https://arxiv.org/abs/2204.03458)
  - [How do AI models generate videos?](https://www.technologyreview.com/2025/09/12/1123562/how-do-ai-models-generate-videos/)
  - [Demystifying Video Generation Models](https://adityang5.medium.com/demystifying-video-generation-models-cfac8dbe1913)
  - +1 more

## 5. Bottleneck Analysis

Bottleneck analysis identifies whether a given inference workload is limited by compute or by memory bandwidth, which determines which optimizations will actually improve performance. The core tool is the ops:byte ratio: comparing a GPU's peak FLOPS against i…

  - [The Next AI Bottleneck Isn’t the Model: It’s the Inference System](https://towardsdatascience.com/the-next-ai-bottleneck-isnt-the-model-its-the-inference-system/)
  - [Performance Analysis and Bottleneck Identification in AI Workflows](https://multicorewareinc.com/performance-analysis-and-bottleneck-identification-in-ai-workflows/)
  - [Distributed AI Inference: Why Placement Is the New Bottleneck](https://www.akamai.com/blog/cloud/distributed-ai-inference-why-placement-new-bottleneck)
  - [Inference Optimization Course](https://www.youtube.com/playlist?list=PLXV1pCewfApE)

- **Ops:Byte Ratio**
  - The ops:byte ratio is a property of GPU hardware that expresses the balance between compute throughput and memory bandwidth. It is calculated by dividing peak FLOPS by peak memory…
  - [A guide to LLM inference and performance](https://www.baseten.co/blog/llm-transformer-inference-guide/)
  - [Understanding Performance](https://docs.nvidia.com/deeplearning/performance/dl-performance-gpu-background/index.html#understand-perf)
- **Arithmetic Intensity**
  - Arithmetic intensity is a property of an algorithm: the number of floating-point operations performed per byte of memory read or written. A large matrix multiplication has high ar…
  - [A guide to LLM inference and performance](https://www.baseten.co/blog/llm-transformer-inference-guide/)
  - [Arithmetic Intensity : Understand Op limits — Memory or Compute](https://medium.com/better-ml/arithmetic-intensity-understand-op-limits-memory-or-compute-342fd15342bb)
  - [Arithmetic Intensity Explained: The Formula and Why It Predicts GPU Speedup](https://ayoob.ai/blog/webgpu-matrix-multiplication-gemm-arithmetic-intensity)
  - +1 more
- **Roofline Model** `(layout)`
  - The roofline model is a visual framework for reasoning about hardware performance limits. It plots arithmetic intensity on the x-axis against achievable performance on the y-axis,…
  - [What is the roofline model?](https://modal.com/gpu-glossary/perf/roofline-model)
  - [Calculating inference bottlenecks](https://learn-inference.com/chapters/models/bottlenecks)
  - [A very short intro to the Roofline model](https://www.youtube.com/watch?v=IrkNZG8MJ64)
- **LLM Inference Bottlenecks** `(layout)`
  - LLM prefill is compute-bound because it processes the entire input sequence as one large matrix multiplication, performing many operations per byte loaded. LLM decode is memory-bo…
  - [AI Systems Performance Engineering](https://www.oreilly.com/library/view/ai-systems-performance/9781098170202/)
  - [Common Bottlenecks in LLM Inference at Scale (And How to Fix Them)](https://www.yottalabs.ai/post/common-bottlenecks-in-llm-inference-at-scale-and-how-to-fix-them)
  - [GPU Glossary](https://modal.com/gpu-glossary)
  - +1 more

## 6. Attention Optimization

Attention optimization refers to techniques designed to improve the computational efficiency and memory usage of the attention mechanism within transformer models. Because standard attention scales quadratically with input sequence length, these optimizations…

  - [Attention Mechanism Innovation: Next-Generation Focus](https://translated.com/resources/attention-mechanism-innovation-next-generation-focus)
  - [Advanced Attention Mechanisms in Transformer LLMs](https://pub.towardsai.net/advanced-attention-mechanisms-in-transformer-llms-44cac04ec356?gi=22c6a00772a8)
  - [​Sequential Attention: Making AI models leaner and faster without sacrificing accuracy](https://research.google/blog/sequential-attention-making-ai-models-leaner-and-faster-without-sacrificing-accuracy/)

- **FlashAttention**
  - FlashAttention is a series of hand-optimized CUDA kernels that compute attention with fewer reads and writes to GPU memory by fusing the attention algorithm into a single kernel.…
  - [Dao-AILab/flash-attention](https://github.com/Dao-AILab/flash-attention)
  - [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135)
  - [Flash Attention: The Fastest Attention Mechanism?](https://www.youtube.com/watch?v=eJn6zsbrqUM)
  - +1 more
- **PagedAttention** `(layout)`
  - PagedAttention stores the KV cache in fixed-size pages rather than a single contiguous memory block, allowing it to be distributed across GPU memory without fragmentation. It uses…
  - [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180)
  - [PagedAttention](https://handbook.modular.com/inference-optimization/pagedattention/)
  - [PagedAttention: Behind vLLM's Insane Speed](https://www.youtube.com/watch?v=6uPnLkCiy5g)
- **Attention Variants**
  - Newer attention algorithms reduce the quadratic time complexity of standard attention. Sliding window attention limits each token to attending to the nearest w tokens, turning O(N…
  - [Longformer: The Long-Document Transformer](https://arxiv.org/abs/2004.05150)
  - [Reformer: The Efficient Transformer](https://arxiv.org/abs/2001.04451)
  - [Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation](https://arxiv.org/abs/2108.12409)
  - +1 more

## 7. GPU Architecture

GPU architecture determines the hard limits of what inference can achieve on a given device. This group covers compute, memory, interconnects, and sizing — the four dimensions an inference engineer needs to understand to make informed decisions about hardware…

  - [Programming Massively Parallel Processors](https://www.goodreads.com/work/editions/10244675)
  - [Intro to GPUs](https://max.modular.com/gpu/architecture/)
  - [GPU Glossary](https://modal.com/gpu-glossary)
  - [How do Graphics Cards Work? Exploring GPU Architecture](https://www.youtube.com/watch?v=h9Z4oGN89MU)

- **Memory**
  - GPU memory determines what fits on a single device and how fast data can move through the compute units. VRAM capacity sets the upper limit on model size and KV cache; VRAM bandwi…
  - [What is GPU Memory and Why it Matters for LLM Inference](https://www.bentoml.com/blog/what-is-gpu-memory-and-why-it-matters-for-llm-inference)
  - [What is GPU Memory (VRAM)?](https://www.ertas.ai/glossary/gpu-memory)
  - [NPU vs. CPU vs. GPU vs. TPU: AI Hardware Compared](https://www.youtube.com/watch?v=d3SqH0UBLEY&t=58s)
  - +1 more
- **Instances and Interconnects**
  - Within a node, NVLink connects GPUs one-to-one at up to 1800 GB/s on Blackwell, and NVSwitch creates an all-to-all fabric across all eight GPUs. Between nodes, InfiniBand provides…
  - [NVLink and NVSwitch](https://www.nvidia.com/en-us/data-center/nvlink/)
  - [NVIDIA InfiniBand](https://www.nvidia.com/en-us/networking/products/infiniband/)
  - [Instances](https://www.baseten.co/inference-engineering/book/03-hardware/instances/)
  - +1 more
- **Grace and Vera CPUs** `(layout)`
  - NVIDIA's ARM-based Grace and Vera CPUs connect to their paired GPUs via NVLink Chip-to-Chip at up to 900 GB/s, far higher than standard PCIe connections. This high-bandwidth CPU-G…
  - [NVIDIA Grace CPU](https://www.nvidia.com/en-us/data-center/grace-cpu/)
  - [NVIDIA Vera CPU](https://www.nvidia.com/en-us/data-center/vera-cpu/)
  - [NVIDIA Vera/Rubin](https://cb4uhost.com/gpus/vera-rubin)
  - +1 more
- **Sizing and Procurement**
  - Estimating GPU requirements starts with VRAM: roughly 1 GB per billion parameters at FP8 for weights, plus at least 50 percent headroom for the KV cache. This total is rounded up…
  - [Designing Data-Intensive Applications](https://dataintensive.net/)
  - [Site Reliability Engineering](https://sre.google/books/)
  - [SemiAnalysis](https://semianalysis.com/)
  - +2 more

## 8. GPU Models

Knowing the GPU landscape — which devices are available, what they offer, and how they compare — is practical knowledge for procurement decisions, capacity planning, and understanding which optimizations apply to which hardware. This group covers the NVIDIA a…

  - [12 best GPUs for AI and machine learning in 2026](https://northflank.com/blog/best-gpu-for-ai)
  - [GPU machine types](https://docs.cloud.google.com/compute/docs/gpus)
  - [Every 2026 GPU Brand Explained: What’s the Real Difference?](https://www.youtube.com/watch?v=namWLTrbA1A)

- **NVIDIA**
  - NVIDIA GPUs are the dominant hardware for inference due to their combination of Tensor Core compute, HBM bandwidth, NVLink interconnects, and the CUDA software ecosystem. The thre…
  - [Top 12 NVIDIA GPUs for AI Training & Inference in 2026](https://www.atlantic.net/gpu-server-hosting/top-nvidia-gpus-for-ai-training-and-inference/)
  - [Every Nvidia Graphics Card Explained as Simply as Possible](https://www.youtube.com/watch?v=UwPezhj2zoY)
- **Other Accelerators**
  - Alternatives to NVIDIA GPUs include AMD MI350, Google TPUs, AWS Inferentia and Trainium, Cerebras WSE-3, and Groq LPUs. Each offers a specific advantage: AMD provides CUDA-compati…
  - [On-Device AI Without NVIDIA](https://www.buildmvpfast.com/blog/on-device-ai-without-nvidia-apple-silicon-intel-alternatives-2026)
  - [Top 12 Cloud GPU Providers for AI and Machine Learning in 2026](https://www.runpod.io/articles/guides/top-cloud-gpu-providers)
  - [Every 2026 GPU Brand Explained: What’s the Real Difference?](https://www.youtube.com/watch?v=namWLTrbA1A)

## 9. Local and Edge Inference

Not all inference runs in a datacenter. Desktop and mobile deployments have different hardware constraints, tooling ecosystems, and use cases from cloud inference. This group covers the patterns and tools for running models on consumer hardware and mobile dev…

  - [What Is Edge Inference?](https://aws.amazon.com/what-is/edge-inference/)
  - [AI-Focused Edge Inference: Use Cases And Guide for Enterprise](https://www.mirantis.com/blog/ai-focused-edge-inference-use-cases-and-guide-for-enterprise/)
  - [What Is Local Inference? Definition & Requirements](https://ltx.io/glossary/local-inference)
  - [What is Edge AI?](https://www.youtube.com/watch?v=QXuvUW4B7jU&t=232s)

- **Desktop Inference**
  - Desktop inference runs on consumer hardware, primarily Apple M-series unified memory systems and high-end NVIDIA consumer GPUs. Apple hardware offers very large unified memory cap…
  - [Ollama](https://ollama.com/)
  - [LM Studio](https://lmstudio.ai/)
  - [ComfyUI](https://github.com/comfyanonymous/ComfyUI)
  - +1 more
- **Mobile Inference** `(layout)`
  - Mobile devices run inference using vendor frameworks: Google's AI Edge SDK for Android and Apple's Foundation Models and Core ML for iOS. Hardware limitations restrict practical m…
  - [Shifting AI inference from the cloud to your phone can reduce AI costs](https://www.qualcomm.com/news/onq/2025/09/shifting-ai-inference-from-the-cloud-to-your-phone-can-reduce-ai-costs)
  - [LLM Inference guide for Android](https://developers.google.com/edge/mediapipe/solutions/genai/llm_inference/android)
  - [Cactus: High-Performance AI Inference on Any Smartphone](https://huggingface.co/blog/rshemet/cactus-on-device-inference)

## 10. CUDA

CUDA is NVIDIA's proprietary platform for programming GPUs, consisting of a kernel language (C++), a driver for hardware management, and a runtime API for launching kernels. Every inference engine, framework, and library in the NVIDIA ecosystem depends on CUD…

  - [CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/)
  - [cuBLAS Documentation](https://docs.nvidia.com/cuda/cublas/)
  - [An Even Easier Introduction to CUDA (Updated)](https://developer.nvidia.com/blog/even-easier-introduction-cuda/)
  - [CUDA Programming Course – High-Performance Computing with GPUs](https://www.youtube.com/watch?v=86FAWCzIe_4)

- **Kernel Selection and Fusion**
  - A CUDA kernel is a function that runs in parallel across thousands of GPU threads simultaneously. Kernel selection is choosing the best existing kernel for a specific operation; k…
  - [What Is a CUDA Kernel? A Visual Explainer](https://llm-stats.com/blog/research/what-is-a-cuda-kernel)
  - [From Zero to GPU: A Guide to Building and Scaling Production-Ready CUDA Kernels](https://huggingface.co/blog/kernel-builder)
  - [How to profile CUDA kernels in PyTorch](https://www.youtube.com/watch?v=LuhJEEJQgUM)
  - +1 more
- **Writing Custom Kernels**
  - Custom kernels are written when existing libraries do not fully utilize a GPU's capabilities for a specific operation or architecture. Most production kernels are written in C++ u…
  - [CUDA by Example: An Introduction to General-Purpose GPU Programming](https://developer.nvidia.com/cuda-example)
  - [cuBLAS Documentation](https://docs.nvidia.com/cuda/cublas/)
  - [Introduction to CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/part1.html)
  - +1 more

## 11. Frameworks and Libraries

Frameworks and libraries sit above CUDA and below inference engines, providing the abstractions that inference engineers interact with most directly. This group covers PyTorch and the Hugging Face ecosystem that supply the model implementations and tooling th…

- **PyTorch**
  - PyTorch is the standard Python framework for building and running neural networks. It abstracts CUDA into a tensor operation API and provides automatic differentiation for trainin…
  - [PyTorch Performance Tuning Guide](https://pytorch.org/tutorials/recipes/recipes/tuning_guide.html)
  - [Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)
  - [Creating a conda Environment for Pytorch and Cuda](https://www.youtube.com/watch?v=_z6WPasIK8U)
  - +1 more
- **Safetensors** `(layout)`
  - Safetensors is the standard format for storing and distributing open model weights. It uses memory mapping for fast, zero-copy loading and prevents execution of arbitrary code dur…
  - [Safetensors](https://huggingface.co/docs/safetensors/index)
  - [safetensors](https://github.com/safetensors/safetensors)
  - [SafeTensors: Efficient Serialization Format for Deep Learning](https://medium.com/@nishthakukreti.01/safetensors-efficient-serialization-format-for-deep-learning-57364317be43)
  - +1 more
- **Hugging Face Transformers and Diffusers**
  - The transformers and diffusers libraries provide reference implementations of popular LLM and image/video generation architectures. They are not designed for production serving bu…
  - [Hugging Face Course](https://www.youtube.com/playlist?list=PLo2EIpI_JMQvWfQndUesu0nPBAtZ9gP1o)
  - [Hugging Face Diffusers](https://huggingface.co/docs/diffusers/index)
  - [Hugging Face Transformers](https://huggingface.co/docs/transformers/index)
  - +1 more

## 12. Model Formats and Runtimes

Before a model can serve requests, its weights must be stored, loaded, and compiled into an executable form. This group covers the file formats used to distribute weights and the runtimes that compile them into optimized inference engines for specific hardwar…

  - [Common AI Model Formats](https://huggingface.co/blog/ngxson/common-ai-model-formats)
  - [Model Weights File Formats in Machine Learning](https://learnopencv.com/model-weights-file-formats-in-machine-learning/)

- **TensorRT**
  - TensorRT is NVIDIA's high-performance inference runtime that compiles PyTorch or ONNX models into optimized engines using fused kernels, quantization, and hardware-specific tuning…
  - [TensorRT Documentation](https://docs.nvidia.com/deeplearning/tensorrt/)
  - [TensorRT](https://github.com/nvidia/tensorrt)
  - [Inference Optimization with NVIDIA TensorRT](https://www.youtube.com/watch?v=UnIuMXGylfY&list=PLDvBZlLoGspySJggUWsdB40SyGjIcxaxp)
- **ONNX Runtime**
  - ONNX Runtime is an open-source inference runtime that executes models exported to the ONNX format, which stores both weights and a computation graph for cross-platform portability…
  - [ONNX Runtime](https://onnxruntime.ai/)
  - [ONNX Runtime Tutorials](https://onnxruntime.ai/docs/tutorials/)
  - [ONNX – open format for machine learning models​](https://www.youtube.com/watch?v=0t2jOBZSd6s)
- **SGLang** `(layout)`
  - SGLang is a high-throughput inference engine with a flexible frontend language for customizing server behavior. It has strong support for MoE models like DeepSeek and Qwen and wor…
  - [sglang Docs](https://docs.sglang.io/docs/get-started/quickstart)
  - [sgl-project/sglang](https://github.com/sgl-project/sglang)
  - [SGLang vs vLLM: Which LLM Inference Framework Should You Use?](https://www.youtube.com/watch?v=18AkpuX3vkY)
  - +1 more

## 13. Inference Engines

Inference engines are the core serving layer that takes model weights and handles requests at production scale. They implement continuous batching, memory management, parallelism, and optimization techniques so engineers do not have to implement these from sc…

  - [What is an Inference Engine & Why it’s Essential for Scalable AI](https://inference.net/content/inference-engine/)
  - [The AI Engineer's Guide to Inference Engines and Frameworks](https://read.theaimerge.com/p/the-ai-engineers-guide-to-inference)
  - [Why so many inference engines..?](https://www.youtube.com/watch?v=_xM8scs4_x4)

- **vLLM**
  - vLLM is the most widely adopted LLM inference engine, offering broad support for model architectures, hardware platforms (NVIDIA, AMD, Google TPUs), and optimization techniques in…
  - [vLLM Docs](https://docs.vllm.ai/en/latest/getting_started/quickstart/)
  - [vllm-project/vllm](https://github.com/vllm-project/vllm)
  - [vLLM Course](https://www.youtube.com/playlist?list=PLUBL8w2KtS3M2if8k6-Om_7_sIV_swKRA)
  - +1 more
- **TensorRT-LLM**
  - TensorRT-LLM is NVIDIA's inference engine combining PyTorch-based model execution with proprietary NVIDIA kernels unavailable in other engines. It achieves the highest performance…
  - [TensorRT-LLM](https://developer.nvidia.com/tensorrt#inference)
  - [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
  - [TensorRT-LLM is Game Changer](https://www.youtube.com/watch?v=FWhK4O1RXxs)
  - +1 more
- **NVIDIA GenAI-Perf** `(layout)`
  - GenAI-Perf is NVIDIA's inference benchmarking tool, designed to work across TensorRT-LLM, Triton Inference Server, and OpenAI-compatible endpoints. It generates synthetic workload…
- **Locust** `(layout)`
  - Locust is a general-purpose open-source load testing framework written in Python. In inference benchmarking it is used to simulate realistic user traffic patterns — including requ…
  - [Locust](https://locust.cloud/)
  - [locust](https://github.com/locustio/locust)
  - [LLM Locust: A Tool for Benchmarking LLM Performance](https://www.truefoundry.com/blog/llm-locust-a-tool-for-benchmarking-llm-performance)
- **NVIDIA Dynamo**
  - Dynamo is NVIDIA's open-source distributed serving platform that sits above inference engines and provides orchestration for large-scale deployments. It adds KV-aware routing, dis…
  - [NVIDIA Dynamo Documentation](https://docs.nvidia.com/dynamo/latest/index.html)
  - [NVIDIA Dynamo](https://www.nvidia.com/en-us/ai/dynamo/)
  - [Distributed Inference 101: Getting Started with NVIDIA Dynamo](https://www.youtube.com/watch?v=1bRmskFCnqY)
  - +1 more

## 14. Benchmarking and Profiling

Benchmarking and profiling are how inference engineers turn intuition into evidence. Benchmarking measures system-level throughput and latency under load; profiling zooms in to identify which specific operations are consuming time. Both are prerequisites for…

  - [Benchmarking AI Inference Providers: How to Compare Performance Fairly](https://www.gmicloud.ai/en/blog/benchmarking-ai-inference-providers)
  - [Benchmarking AI inference on CPUs: A transparent blueprint for the enterprise](https://next.redhat.com/2026/05/28/benchmarking-ai-inference-on-cpus-a-transparent-blueprint-for-the-enterprise/)
  - [LLM Inference Benchmarking: Fundamental Concepts](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/)

- **SGLang Genai-bench**
  - SGLang Genai-bench is a benchmarking tool built into the SGLang project for measuring LLM inference throughput and latency under realistic request distributions. It supports varia…
  - [GenAI Bench](https://sgl-project.github.io/genai-bench/)
  - [genai-bench](https://github.com/sgl-project/genai-bench)
- **Performance Benchmarking**
  - Benchmarking measures inference service performance under realistic workloads. Good benchmarks simulate realistic input and output sequence lengths, concurrency patterns, and requ…
  - [LLM Inference Benchmarking: Fundamental Concepts](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/)
  - [AI Inference Performance Benchmarks](https://developer.nvidia.com/deep-learning-performance-training-inference/ai-inference)
- **Profiling Performance**
  - Profiling reveals where time is spent within a benchmark, identifying which operations consume the most compute or memory. Tools include PyTorch Profiler, NVIDIA Nsight Systems fo…
  - [PyTorch Profiler](https://pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)
  - [NVIDIA Nsight Systems](https://developer.nvidia.com/nsight-systems)

## 15. Quantization

Quantization converts model weights and other values from their native precision to a lower-precision format. Cutting precision in half doubles memory bandwidth for decode and enables twice the FLOPS for prefill on compatible Tensor Cores. The tradeoff is pot…

  - [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://github.com/mit-han-lab/llm-awq)
  - [bitsandbytes](https://github.com/TimDettmers/bitsandbytes)
  - [SmoothQuant](https://github.com/mit-han-lab/smoothquant)
  - [What is quantization?](https://www.ibm.com/think/topics/quantization)
  - +1 more

- **Quantization-Aware Training**
  - Quantization-aware training computes scale factors and optimizes model weights jointly during training so the final model is already calibrated for the target low-precision format…
  - [What is quantization aware training?](https://www.ibm.com/think/topics/quantization-aware-training)
  - [How Quantization Aware Training Enables Low-Precision Accuracy Recovery](https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/)
  - [Quantization Aware Training (QAT) With a Custom DataLoader](https://www.youtube.com/watch?v=s3tqqBaRuHE)
- **Post-Training Quantization**
  - Post-training quantization converts finished model weights to lower precision after training is complete, using a small calibration dataset to compute per-layer scale factors that…
  - [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://github.com/mit-han-lab/llm-awq)
  - [bitsandbytes](https://github.com/TimDettmers/bitsandbytes)
  - [SmoothQuant](https://github.com/mit-han-lab/smoothquant)
  - +3 more
- **Measuring Quality Impact**
  - After quantizing a model, quality must be validated against the original. Three methods are used: perplexity scoring (lower is better, with minimal increase after quantization), s…
  - [Perplexity for LLM Evaluation](https://www.comet.com/site/blog/perplexity-for-llm-evaluation/)
  - [AI Benchmarks Explained: MMLU, ARC-AGI, and SWE-bench](https://lumichats.com/blog/ai-benchmarks-explained-mmlu-arc-agi-swe-bench-2026)
  - [What is perplexity?](https://www.youtube.com/watch?v=NURcDHhYe98&t=10s)
  - +1 more
- **ModelOpt**
  - ModelOpt is NVIDIA's toolkit for post-training quantization, supporting FP8, INT8, FP4, MXFP8, MXFP4, and NVFP4 output formats. It integrates with PyTorch and exports quantized mo…
  - [Optimize Models with NVIDIA Model Optimizer](https://www.jetson-ai-lab.com/tutorials/modelopt-on-jetson/)
  - [Model Quantization: Post-Training Quantization Using NVIDIA Model Optimizer](https://developer.nvidia.com/blog/model-quantization-post-training-quantization-using-nvidia-model-optimizer/)
  - [Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer)
  - +1 more

## 16. Speculative Decoding

Speculative decoding takes advantage of spare compute during memory-bound decode by generating multiple draft tokens and validating them in a single forward pass. If the target model accepts N draft tokens, the forward pass produces N+1 tokens instead of one.…

  - [An Introduction to Speculative Decoding for Reducing Latency in AI Inference](https://developer.nvidia.com/blog/an-introduction-to-speculative-decoding-for-reducing-latency-in-ai-inference/)
  - [Speculative Decoding - vLLM](https://docs.vllm.ai/en/latest/features/speculative_decoding/)
  - [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
  - [Faster LLMs: Accelerate Inference with Speculative Decoding](https://www.youtube.com/watch?v=VkWlLSTdHs8)
  - +1 more

- **Structured Outputs**
  - Structured outputs constrain model generation to a defined schema — typically JSON, a specific data type, or a function signature — so that downstream code can parse the result di…
  - [vLLM Structured Outputs](https://docs.vllm.ai/en/latest/features/structured_outputs.html)
  - [SGlang Structured Outputs](https://docs.sglang.ai/advanced_features/structured_outputs.html)
  - [Outlines: structured generation](https://github.com/dottxt-ai/outlines)
  - +2 more
- **Draft-Target Speculative Decoding**
  - Draft-target speculation uses a small draft model, typically at least ten times smaller than the target, to generate draft tokens for the target model to verify. The draft model s…
  - [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)
  - [An Introduction to Speculative Decoding for Reducing Latency in AI Inference](https://developer.nvidia.com/blog/an-introduction-to-speculative-decoding-for-reducing-latency-in-ai-inference/)
  - [Draft-Target Speculative Decoding Simulation](https://www.deep-ml.com/problems/430)
- **Constrained Decoding**
  - Constrained decoding is the mechanism that enforces structured outputs at the token level. At each sampling step, logits for tokens that would violate the active schema or grammar…
  - [Guidance: guided generation](https://github.com/guidance-ai/guidance)
  - [Outlines: structured generation](https://github.com/dottxt-ai/outlines)
  - [A Guide to Structured Generation Using Constrained Decoding](https://www.aidancooper.co.uk/constrained-decoding/)
  - +1 more
- **EAGLE**
  - EAGLE is a purpose-built speculation method where a small draft model is trained to accept hidden states from the target model as input. By seeing the target's internal representa…
  - [EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty](https://arxiv.org/abs/2401.15077)
  - [EAGLE-2: Faster Inference of Language Models with Dynamic Draft Trees](https://arxiv.org/abs/2406.16858)
  - [EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test](https://arxiv.org/abs/2503.01840)
  - +2 more

## 17. Caching

Caching reuses previously computed KV values to avoid redundant prefill computation across requests that share common context. It is one of the most impactful techniques for reducing TTFT in workloads with long system prompts or multi-turn conversations. This…

  - [KV Caching Explained: Optimizing Transformer Inference Efficiency](https://huggingface.co/blog/not-lain/kv-caching)
  - [KV Caching in LLMs: A Guide for Developers](https://machinelearningmastery.com/kv-caching-in-llms-a-guide-for-developers/)
  - [KV Cache: The Trick That Makes LLMs Faster](https://www.youtube.com/watch?v=gpp57x_z_Jg)
  - [The KV Cache: Memory Usage in Transformers](https://www.youtube.com/watch?v=80bIUggRJf4&t=247s)

- **Caching Approaches**
  - KV cache reuse is the primary caching strategy in LLM inference, covering both prefix caching (reusing cached KV values across requests that share a common prefix) and KV cache of…
  - [LMCache](https://github.com/LMCache/LMCache)
  - [What is Prompt Caching?](https://www.ibm.com/think/topics/prompt-caching)
  - [What is Prompt Caching? Optimize LLM Latency with AI Transformers](https://www.youtube.com/watch?v=u57EnkQaUTY)
  - +1 more
- **KV Cache Storage**
  - KV caches can be stored in GPU VRAM (fastest, tens to hundreds of gigabytes), CPU RAM (slower, hundreds of gigabytes to terabytes), local SSD, or networked SSD. Moving less freque…
  - [LMCache](https://github.com/LMCache/LMCache)
  - [KV Cache Storage Is the New AI Inference Bottleneck](https://xinnor.io/blog/kv-cache-storage-is-the-new-ai-inference-bottleneck-how-lustre-ro-pcc-and-xiraid-make-shared-storage-competitive-with-local-nvme-for-long-context-llm-serving/)
  - [Stop Calling It KV Cache: It’s Something Much Bigger](https://blog.lmcache.ai/en/2026/04/28/stop-calling-it-kv-cache-its-something-much-bigger/)
  - +1 more
- **Cache-Aware Routing**
  - In deployments with multiple replicas, cache-aware routing directs requests to the replica most likely to have a matching prefix already in its KV cache. Without this, a user in a…
  - [Why Agentic Inference Needs Prefix-Aware Routing Infrastructure](https://www.coreweave.com/blog/why-agentic-inference-needs-prefix-aware-routing-infrastructure)
  - [Enabling inference at massive scale with hybrid storage for KV cache offloading.](https://www.seagate.com/es/es/resources/enabling-inference-at-massive-scale-with-hybrid-storage-for-kv-cache-offloading/)
  - [KV Cache Aware Routing](https://docs.vllm.ai/projects/production-stack/en/vllm-stack-0.1.5/tutorials/kvaware.html)
  - +1 more
- **Long Context Handling**
  - Long sequences produce KV caches large enough to strain GPU memory, slow down decode, and increase prefill time. Techniques for handling long context include FlashAttention for me…
  - [Ring Attention with Blockwise Transformers for Near-Infinite Context](https://arxiv.org/abs/2310.01889)
  - [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864)
  - [What is Long Context and Why Does it Matter for AI?](https://cloud.google.com/transform/the-prompt-what-are-long-context-windows-and-why-do-they-matter)
  - +2 more

## 18. Model Parallelism

When a model is too large to fit on a single GPU, or when serving latency requires more compute than one device can provide, model parallelism distributes the workload across multiple GPUs or nodes. This group covers the three parallelism strategies and their…

  - [Model Parallelism](https://huggingface.co/docs/transformers/v4.13.0/en/parallelism)
  - [LLM Model Parallelism](https://www.youtube.com/watch?v=DryXbg48bLc)
  - [How LLMs use multiple GPUs](https://www.youtube.com/watch?v=4i76hmmnJEo)

- **Pipeline Parallelism**
  - Pipeline Parallelism splits an LLM's layers into sequential stages and assigns each stage to a different GPU or node. Unlike Tensor Parallelism, each GPU holds complete layers rat…
  - [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
  - [LLM Training — Fundamentals of Pipeline Parallelism](https://medium.com/byte-sized-ai/pipeline-parallelism-explained-in-2-mins-6bdf1ab29053)
  - [Pipeline Parallelism](https://docs.pytorch.org/docs/2.14/distributed.pipelining.html)
  - +1 more
- **Tensor Parallelism**
  - Tensor Parallelism splits each layer's weight matrices across multiple GPUs and distributes the matmul computation. Each GPU handles a shard of each layer and the results are comb…
  - [NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)
  - [Tensor Parallelism](https://huggingface.co/docs/text-generation-inference/en/conceptual/tensor_parallelism)
  - [Demystifying Tensor Parallelism](https://robotchinwag.com/posts/demystifying-tensor-parallelism/)
  - +1 more
- **Expert Parallelism**
  - Expert Parallelism distributes MoE experts across GPUs so each GPU hosts multiple complete experts. Tokens are routed to the GPU holding their activated experts, and each expert r…
  - [Expert parallelism](https://huggingface.co/docs/transformers/en/expert_parallelism)
  - [Expert Parallelism: Scaling Mixture-of-Experts Models](https://www.digitalocean.com/community/tutorials/expert-parallelism-in-deep-learning)
  - [Expert Parallelism: Distributing Experts Across Devices](https://apxml.com/courses/mixture-of-experts/chapter-4-scaling-moe-distributed-training/expert-parallelism-moe)
- **Multi-Node Inference**
  - Multi-node inference spreads a model across more than eight GPUs using InfiniBand for inter-node communication. It is necessary for the largest models where a single node lacks su…
  - [How multi-node inference works for massive LLMs like DeepSeek-R1](https://www.baseten.co/blog/how-multi-node-inference-works-llms-deepseek-r1/#from-single-node-to-multi-node-infrastructure)
  - [AI Models Are Huge, but Your GPUs Aren’t: Mastering Multi-Node Distributed Inference](https://www.youtube.com/watch?v=MQR8jyTR5QE&xstg=CAMSEBUJ_b-oH-PhF0yjBgb_zzE%3D)

## 19. Disaggregation

Disaggregation separates the prefill and decode phases onto independent GPU instances that can scale separately. The prefill engine processes the input sequence and sends the resulting KV cache to the decode engine via the hardware interconnect. This removes…

  - [Beyond the Buzz: A Pragmatic Take on Inference Disaggregation](https://arxiv.org/abs/2506.05508)
  - [Disaggregated Serving](https://llm-d.ai/docs/architecture/advanced/disaggregation)
  - [Disaggregated Serving in LLM Inference, Explained](https://handbook.modular.com/inference-optimization/prefill-decode-disaggregation/)
  - [Encoder Disaggregation in vLLM: Scaling Multimodal Serving with EPD](https://vllm.ai/blog/2026-11-11-encoder-disaggregation-epd)
  - +1 more

- **NVIDIA Dynamo**
  - Dynamo supports conditional disaggregation, where requests are first sent to the decode engine and only routed to a prefill engine when the input is long or not already cached. Th…
  - [NVIDIA Dynamo Documentation](https://docs.nvidia.com/dynamo/latest/index.html)
  - [Disaggregated Serving](https://docs.nvidia.com/dynamo/kubernetes/disaggregated-serving/overview)
  - [NVIDIA Dynamo 1.0: Disaggregated LLM Inference Deployment Guide (2026)](https://www.spheron.network/blog/nvidia-dynamo-disaggregated-inference-guide/)
  - +1 more

## 20. Vision Language Models (VLMs)

VLMs combine a large language model with a small vision encoder that converts input images or video into a sequence of visual tokens. A high-resolution image typically adds about 1,000 tokens to the input sequence. All LLM inference optimization techniques ap…

  - [A Multimodal World - Hugging Face Computer Vision Course](https://huggingface.co/learn/computer-vision-course/en/unit4/multimodal-models/a_multimodal_world)
  - [Vision Language Models Explained](https://huggingface.co/blog/vlms)
  - [What Are Vision Language Models? How AI Sees & Understands Images](https://www.youtube.com/watch?v=lOD_EE96jhM)
  - [Vision Language Models (VLMs)](https://www.youtube.com/playlist?list=PLg9z7TXgYiH3ZOyOENDy72vLMLrmD50Ze)

- **Video Processing for VLMs**
  - One second of video contains 24 frames, each requiring roughly 1,000 tokens to represent at full resolution. This makes video inputs extremely long-context workloads. Frame rate r…
  - [Awesome LLMs for Video Understanding](https://github.com/yunlong10/Awesome-LLMs-for-Video-Understanding)
  - [Vision Language Model Prompt Engineering Guide for Image and Video Understanding](https://developer.nvidia.com/blog/vision-language-model-prompt-engineering-guide-for-image-and-video-understanding/)
  - [Exploring the Limits of VLMs: A Dataset for Evaluating Text-to-Video Generation](https://dl.acm.org/doi/full/10.1145/3702250.3702298)
  - +2 more
- **Omni-Modal Models**
  - Omni models accept multiple input modalities and produce multiple output types in a single model. They avoid the latency of running separate specialized models in sequence but oft…
  - [What Is an Omni-Model?](https://www.nvidia.com/en-us/glossary/omni-model/)
  - [Omni-Modal Models](https://www.baseten.co/inference-engineering/book/06-modalities/vision-language-models/#omni-modal-models)
  - [OmniModels: The Unified Architecture for Intelligence](https://medium.com/@frinktyler1445/omnimodels-the-unified-architecture-for-intelligence-89856a63e975)
  - +1 more

## 21. Embedding Models

Embedding models convert variable-length text or image input into a fixed-length vector that encodes semantic meaning. These vectors are used in RAG, search, recommendation, and agent memory systems. Embedding inference has two distinct traffic profiles: high…

  - [Hugging Face Embedding Models](https://huggingface.co/models?pipeline_tag=feature-extraction)
  - [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805)
  - [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084)
  - [Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147)
  - +2 more

- **LLM-based Models**
  - LLM-based embedding models use a decoder-only transformer backbone, typically between one and eight billion parameters, to produce higher-quality semantic representations than BER…
  - [LLM Embeddings Explained: A Visual and Intuitive Guide](https://huggingface.co/spaces/hesamation/primer-llm-embedding?section=what_are_embeddings?)
  - [LLMs are Also Effective Embedding Models: An In-depth Overview](https://arxiv.org/abs/2412.12591)
  - [Understanding Embedding Models in the Context of Large Language Models](https://medium.com/about-ai/understanding-embedding-models-in-the-context-of-large-language-models-02da706ee9b3)
- **Embedding Model Inference** `(layout)`
  - TensorRT-LLM with its optimized XQA attention kernel offers the best performance for embedding models with LLM backbones. FP8 quantization of weights provides performance gains wi…
  - [High-performance embedding model inference](https://www.baseten.co/resources/guide/high-performance-embedding-model-inference/#high-performance-embedding-model-inference-how-to-scale-semantic-search-rag-and-agents)
  - [What Actually Makes Embedding Model Inference Fast?](https://filipmakraduli.substack.com/p/what-actually-makes-embedding-model)
  - [Text Embeddings Inference - HuggingFace](https://huggingface.co/docs/text-embeddings-inference/en/index)

## 22. Speech

Speech inference covers the pipeline from raw audio to text and back, including the detection, transcription, diarization, and synthesis steps that make up voice applications. Each component has distinct inference characteristics and often runs on separate ha…

  - [TTS Models](https://www.baseten.co/inference-engineering/book/06-modalities/tts-models/)
  - [How streaming ASR inference differs from LLM serving](https://www.youtube.com/watch?v=8HJWwD5Uacc)
  - [Speech LLMs: Models that listen and talk back](https://www.youtube.com/watch?v=MyxgEx4_Moo)

- **Voice Activity Detection (VAD)**
  - VAD is a lightweight model that monitors an audio stream or file and identifies segments containing speech, filtering out silence. It is a required preprocessing component in both…
  - [Voice Activity Detection (VAD): The Complete 2026 Guide to Speech Detection](https://picovoice.ai/blog/complete-guide-voice-activity-detection-vad/)
  - [What is voice activity detection (VAD)?](https://soniox.com/wiki/voice-activity-detection)
  - [Voice Activity Detection | The key to realtime voice chat](https://www.youtube.com/watch?v=HUbYXGeR8_c)
- **Automatic Speech Recognition (ASR)**
  - ASR models like Whisper take audio input and produce text transcripts. Whisper is an encoder-decoder model where the decoder, an autoregressive transformer, dominates inference ti…
  - [OpenAI Whisper Models on Hugging Face](https://huggingface.co/openai)
  - [What is automatic speech recognition (ASR)?](https://www.ionos.com/digitalguide/websites/web-development/automatic-speech-recognition/)
  - [What is Automatic Speech Recognition? A Comprehensive Overview of ASR Technology](https://www.assemblyai.com/blog/what-is-asr)
  - +2 more
- **Text-to-Speech (TTS)**
  - Modern TTS models like Orpheus TTS are fine-tuned LLMs with an expanded vocabulary that includes audio tokens. They generate audio token sequences decoded to waveforms by a small…
  - [What is text to speech?](https://www.ibm.com/think/topics/text-to-speech)
  - [Text-to-Speech](https://huggingface.co/tasks/text-to-speech)
  - [TTS Models](https://www.baseten.co/inference-engineering/book/06-modalities/tts-models/)
  - +1 more
- **Streaming TTS**
  - Real-time TTS streams audio continuously over WebSockets rather than returning a complete file after generation finishes. The audio decoder converts token streams to waveforms as…
  - [Streaming TTS](https://soniox.com/wiki/streaming-tts)
  - [Streaming Text-to-Speech](https://www.emergentmind.com/topics/streaming-text-to-speech-tts)
  - [Streaming Speech to Text Models - Kyutai vs Whisper](https://www.youtube.com/watch?v=TTx6M4CCbXk)
- **Speech-to-Speech Models**
  - Speech-to-speech models unify ASR, reasoning, and TTS into a single model by expanding the LLM vocabulary with audio input and output tokens, eliminating the latency of cascading…
  - [What Is Speech-to-Speech? Uses, Benefits & How It Works](https://deepgram.com/learn/what-is-speech-to-speech)
  - [Speech-to-Speech LLMs](https://www.emergentmind.com/topics/speech-to-speech-large-language-models-sllms)
  - [Best Speech-to-Speech Model](https://inworld.ai/resources/best-speech-to-speech-model)
  - +1 more

## 23. Image and Video Generation

Image and video generation inference is compute-bound rather than memory-bound, making it a different optimization problem from LLM serving. This group covers the production patterns, kernel choices, and parallelism techniques specific to diffusion model depl…

  - [Understanding AI Image Generation: Models, Tools, and Techniques](https://www.digitalocean.com/community/tutorials/understanding-ai-image-generation-models-tools-and-techniques)
  - [Understanding AI Video Generation History: Key Concepts and Impact](https://blog.prodia.com/post/understanding-ai-video-generation-history-key-concepts-and-impact)

- **Image Generation Inference**
  - Production image generation inference uses SGLang Diffusion, TensorRT, or hand-optimized PyTorch. The most important optimization target is the attention kernel, where FlashAttent…
  - [Image Generation Inference Mechanics](https://github.com/comfyanonymous/ComfyUI)
  - [What Is Inference in Generative AI: How It Differs From Traditional Model Inference](https://www.gmicloud.ai/en/blog/what-is-inference-in-generative-ai)
  - [Diffusion Models for AI Image Generation](https://www.youtube.com/watch?v=x2GRE-RzmD8)
  - +1 more
- **Video Generation Inference**
  - Video generation models run on full nodes of eight GPUs with a batch size of one because the latent space is too large to batch effectively. Attention over the three-dimensional v…
  - [Cache-DiT](https://github.com/vipshop/cache-dit)
  - [TeaCache: Timestep Embedding Tells: It's Time to Cache for Video Diffusion Model](https://github.com/ali-vilab/TeaCache)
  - [Video Generation Models](https://www.baseten.co/inference-engineering/book/06-modalities/video-generation-models/)
  - +2 more

## 24. Containerization

Containerization packages an inference service and all its dependencies into a Docker image that runs consistently across environments. Inference containers include the CUDA toolkit, Python packages, the inference engine, and any system libraries like ffmpeg…

  - [Docker Documentation](https://docs.docker.com/)
  - [Kubernetes Documentation](https://kubernetes.io/docs/home/)
  - [What is containerization?](https://www.ibm.com/think/topics/containerization)
  - [Containerization Explained](https://www.youtube.com/watch?v=0qotVMX-J5s)

- **Dependency Management**
  - Inference dependency chains are long and fragile due to the tight coupling between CUDA versions, framework versions, and hardware architectures. Pinning exact versions of every d…
  - [Kubernetes Documentation](https://kubernetes.io/docs/home/)
  - [Dependency Management](https://www.baseten.co/inference-engineering/book/07-production/containerization/#dependency-management)
  - [Production in Inference Engineering](https://inferenceengineering.tech/chapters/production/)
- **NIMs**
  - NIMs are pre-built Docker containers provided by NVIDIA for popular open models, available as flexible multi-LLM containers or as GPU- and model-specific optimized containers. The…
  - [NVIDIA NIM for Developers](https://developer.nvidia.com/nim)
  - [NVIDIA NIM Microservices](https://www.nvidia.com/en-us/ai-data-science/products/nim-microservices/)
  - [NVIDIA NIM in Docker](https://docs.docker.com/ai/docker-agent/providers/nvidia/)
  - +1 more

## 25. Autoscaling

Autoscaling dynamically adjusts the number of active model replicas to match incoming traffic, maintaining latency SLAs while minimizing idle GPU spend. Kubernetes is the standard orchestration layer, scaling replicas within a cluster based on traffic signals…

  - [Autoscaling endpoints for LLM inference](https://www.together.ai/blog/autoscaling-endpoints-for-llm-inference)
  - [Autoscaling Inference Endpoints](https://apxml.com/courses/mlops-for-large-models-llmops/chapter-4-llm-deployment-serving-optimization/autoscaling-inference-endpoints)
  - [Best practices for autoscaling large language model (LLM) inference workloads](https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/machine-learning/inference/autoscaling)
  - [Autoscaling your AI agent under load](https://www.youtube.com/watch?v=ESIL0Rzl5VQ&t=91s)

- **Cold Starts** `(layout)`
  - A cold start is the time from zero replicas to serving the first request, including GPU provisioning, container image loading, model weight loading, and inference engine startup o…
  - [Autoscaling endpoints for LLM inference](https://www.together.ai/blog/autoscaling-endpoints-for-llm-inference)
  - [Autoscaling for LLM Inference Serving and Cold Starts](https://www.onesourcecloud.net/cms/autoscaling-llm-inference-serving-cold-starts.html)
  - [GPU Cold Start on Serverless LLM Inference: 4 Fixes That Actually Work (2026)](https://www.spheron.network/blog/gpu-cold-start-llm-inference-2026/)
- **Routing and Load Balancing** `(layout)`
  - Routers make request-level decisions about which replica to send a request to, considering factors like KV cache prefix match and LoRA availability. Load balancers make system-lev…
  - [LLM Inference Serving: Architecture, Routing & Auto-Scaling](https://mbrenndoerfer.com/writing/llm-inference-serving-architecture-scaling-optimization)
  - [LLM Model Routing: Route Queries to the Right Model Automatically](https://neuraltrust.ai/blog/llm-model-routing)
  - [LLM Load Balancing: Concepts, Strategies & Best Practices](https://www.truefoundry.com/blog/llm-load-balancing)
  - +1 more

## 26. Multi-Cloud

Multi-cloud inference distributes GPU capacity across providers and regions to maximize availability, minimize latency, and meet data residency requirements. This group covers procurement strategy, capacity management, geographic routing, and the reliability…

  - [How to Do Agentic AI Inference in a Multicloud, Multi-Model World](https://blog.equinix.com/blog/2025/03/19/how-to-do-agentic-ai-inference-in-a-multicloud-multi-model-world/)
  - [What is multicloud?](https://cloud.google.com/learn/what-is-multicloud?hl=en)
  - [Multi-Cloud GPU Strategy: How to Avoid AI Infrastructure Vendor Lock-In](https://lyceum.technology/magazine/multi-cloud-gpu-avoid-vendor-lock-in/)
  - [What is Multicloud? How Do You Manage It?](https://www.youtube.com/watch?v=AjtdZ3gFRjU)

- **GPU Procurement**
  - Cloud GPUs are available from hyperscalers like AWS and GCP, GPU-focused neoclouds like CoreWeave and Nebius, and secondary markets. Procurement mechanisms include reserved instan…
  - [Multi-Cloud GPU Strategy: How to Avoid AI Infrastructure Vendor Lock-In](https://lyceum.technology/magazine/multi-cloud-gpu-avoid-vendor-lock-in/)
  - [Multi-Cloud GPU Strategy: Definition, Benefits, and Implementation](https://compux.net/docs/concepts/multi-cloud-gpu-strategy/)
- **Capacity Management**
  - Multi-cloud inference pools GPU capacity from multiple cloud providers and regions into a single schedulable resource, treating distinct compute pools as fungible. This requires a…
  - [How we built Multi-cloud Capacity Management (MCM)](https://www.baseten.co/blog/how-we-built-multi-cloud-capacity-management/)
  - [Multi-cloud capacity management](https://learn-inference.com/chapters/production/multi-cloud)
- **Request Queueing** `(layout)`
  - A request queue holds incoming traffic when all active replicas are at capacity while autoscaling brings new replicas online. A first-in, first-out queue is the standard implement…
  - [Efficient Request Queueing – Optimizing LLM Performance](https://huggingface.co/blog/tngtech/llm-performance-request-queueing)
  - [LLM Request Queuing](https://gigagpu.com/llm-request-queuing-concurrent-users/)
  - [Why Do AI Requests Queue? | Inside vLLM](https://www.youtube.com/watch?v=MmRalL3oHMM)
- **Geo-Aware Load Balancing**
  - A global load balancer routes requests to the GPU cluster geographically closest to the requesting user. Network latency accumulates at roughly 5 milliseconds per time zone traver…
  - [How Geographic Load Balancing Improves Performance](https://www.serverion.com/uncategorized/how-geographic-load-balancing-improves-performance/)
  - [Geo-aware load balancing](https://www.baseten.co/resources/guide/the-baseten-inference-stack/#geo-aware-load-balancing)
- **Scale to Zero** `(layout)`
  - Scale to zero allows the system to run zero replicas during periods of no traffic and spin up on demand. It requires fast cold starts and robust queuing to hold incoming requests…
  - [Should LLM Serving Scale to Zero for Cost](https://www.onesourcecloud.net/cms/should-llm-serving-scale-to-zero-cost.html)
  - [Runpod Secrets: Scaling LLM Inference to Zero Cost During Downtime](https://www.runpod.io/articles/guides/runpod-secrets-scale-llm-inference-zero-cost)
  - [Zero Redundancy Optimizer (ZeRO): Scaling LLM Training Without Breaking the Bank](https://medium.com/@adilmaqsood501/zero-redundancy-optimizer-zero-scaling-llm-training-without-breaking-the-bank-ba045b6a805e)

## 27. Testing and Deployment

Deploying inference services safely requires tools for rolling out changes without downtime, estimating costs before committing to a configuration, and maintaining visibility into system health once live. This group covers the deployment, cost, observability,…

  - [Testing and Deployment AI Models](https://www.baseten.co/inference-engineering/book/07-production/testing-and-deployment/)

- **Security and Compliance**
  - Inference infrastructure must protect user inputs, model outputs, and model weights. Standard practices include data encryption, container security, network isolation, and access…
  - [Inference security: How to protect APIs in production AI systems](https://www.gmicloud.ai/zh-tw/blog/inference-security-how-to-protect-apis-in-production-ai-systems)
  - [How to achieve compliance and security in AI inference](https://gcore.com/blog/compliance-and-security-in-ai-inference)
  - [Are your AI Inference and GenAI Environments Secure? These Five Essentials Will Help](https://www.a10networks.com/blog/are-your-ai-inference-and-genai-environments-secure/)
- **Zero-Downtime Deployment**
  - Canary deployments update inference services without interrupting live traffic by routing a small percentage of requests to the new deployment, monitoring for issues, and graduall…
  - [Zero-Downtime Deployments: A Practical Guide for Busy Engineers](https://medium.com/codetodeploy/zero-downtime-deployments-a-practical-guide-for-busy-engineers-2d7b43f1a2bc)
  - [How do software systems achieve zero downtime on new deploys?](https://www.youtube.com/watch?v=BiuQ-sVbWGU)
  - [Zero Downtime Deployments in Kubernetes Explained](https://www.youtube.com/watch?v=Tb1x1KtyVww)
- **Cost Estimation**
  - Dedicated inference cost depends on batch sizing, traffic patterns, and sequence lengths rather than simply on token count. Comparing dedicated versus API costs requires convertin…
  - [The Hidden Economics of LLM Inference](https://www.hebbia.com/blog/the-hidden-economics-of-llm-inference)
  - [LLM Inference Benchmarking: How Much Does Your LLM Inference Cost?](https://developer.nvidia.com/blog/llm-inference-benchmarking-how-much-does-your-llm-inference-cost/)
  - [LLM inference cost: what drives it and how to lower it](https://www.cloudzero.com/blog/inference-cost/)
  - +1 more
- **Observability**
  - Inference observability tracks total request volume, input and output sequence lengths, response codes, latency percentiles (P50, P90, P99 of TTFT, TPS, and end-to-end latency), r…
  - [NVIDIA Nsight Systems](https://developer.nvidia.com/nsight-systems)
  - [LLM Observability: A Complete Guide to Monitoring Production Deployments](https://inference.net/content/llm-observability-monitoring-production-deployments/)
  - [What is LLM Observability? The Ultimate Guide for AI Developers](https://www.comet.com/site/blog/llm-observability/)
  - +1 more

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Basic Terminology

- **Time to First Token (TTFT)**
  - TTFT measures how long it takes for a user to receive the first output token after submitting a request. It is determined primarily by the prefill phase and by queue time. For str…
- **Tokens Per Second (TPS)**
  - TPS measures how many tokens are delivered to the user per second after the first token. It is determined by the decode phase and reflects memory bandwidth efficiency. Per-user TP…
- **Inter-Token Latency (ITL)**
  - ITL is the time between successive generated tokens during decode. An ITL of 10 milliseconds corresponds to 100 tokens per second. It is the per-step measure underlying TPS and is…
- **Latency vs. Throughput**
  - Lower latency means faster responses per user; higher throughput means more total requests served per unit time. These goals are often in tension. Increasing batch size improves t…

### Latency Metrics

- **Latency Percentiles**
  - Mean latency hides outliers. LLM response times follow a right-skewed distribution, so engineers measure P50, P90, P95, and P99. A P99 of several seconds means one in a hundred us…
- **End-to-End Metrics**
  - End-to-end latency includes inference time, network round-trip, queue time, and client-side overhead. Inference-only metrics tell you how well the model server performs; end-to-en…
- **Real-Time Factor (RTF)**
  - RTF measures how quickly an ASR system can process audio relative to its duration. A system that transcribes one hour of audio in six seconds has an RTF of 600x. It is the standar…
- **Prefill and Decode Phases**
  - LLM inference has two distinct phases. Prefill processes the entire input sequence in parallel to build the KV cache and is compute-bound. Decode generates output tokens one at a…

### Inference Phases

- **Online vs. Offline Inference**
  - Online inference serves real-time user-facing requests where latency matters. Offline inference processes large batches of data asynchronously where throughput and cost matter mor…
- **Asynchronous Inference**
  - Asynchronous inference is a fire-and-forget request model where the client submits a job, receives an immediate acknowledgment, and retrieves the result later via a webhook. It is…
- **AI-Native Applications**
  - AI-native applications are products where generative models power the core user experience, from code editors and voice agents to customer support and media generation. Each categ…

### Application Context

- **Consumer vs. B2B Workloads**
  - Consumer applications are cost-sensitive and have unpredictable traffic spikes, requiring flexible autoscaling and low marginal cost. Business-to-business applications prioritize…
- **Reasoning Models**
  - Reasoning models generate an intermediate thinking sequence before producing their final output, adding a third token sequence alongside the input and output. This reasoning trace…
- **Model Selection**
  - The most important decision in model performance optimization is which model to use. Smaller models with fewer parameters are faster and cheaper to serve than larger ones. The goa…
- **Model Evaluation**
  - Model evaluation, or evals, is the practice of systematically measuring model quality for a specific task or domain. Standard intelligence benchmarks like MMLU measure general cap…

### Model Strategy

- **Fine-Tuning**
  - Fine-tuning takes a pretrained foundation model and adapts it to a specific domain by training on additional labeled data. A small fine-tuned model can match a much larger general…
- **Distillation**
  - Distillation trains a smaller student model to emulate a larger teacher model by exposing it to the teacher's probability distributions, not just its final outputs. Unlike fine-tu…
- **Compute**
  - A GPU's compute capability is determined by its Streaming Multiprocessors (SMs), each containing CUDA Cores for general arithmetic and Tensor Cores for matrix multiply-accumulate…

### Hardware

- **Image and Video Generation Bottlenecks**
  - Image and video generation models are compute-bound because each denoising step applies attention over the entire latent space in parallel, similar to LLM prefill. The models are…
- **Hopper**
  - The Hopper architecture, released in 2022 with the H100 and later the H200, introduced FP8 Tensor Cores offering twice the compute throughput of FP16 and asynchronous data transfe…

### Other side boxes

- **Blackwell**
  - The Blackwell architecture, released in late 2024 with the B200 and B300, added FP4 Tensor Cores and new microscaling number formats including MXFP8, MXFP4, and NVFP4. B200 GPUs o…
- **Independent Component Scaling**
  - Multi-model pipelines, like a voice agent that runs VAD, ASR, an LLM, and TTS in sequence, have components with different hardware requirements and traffic patterns. Each componen…

### Speculation Algorithms

- **N-gram Speculation**
  - N-gram speculation builds a dictionary during prefill that maps token prefixes to observed n-gram continuations from the input. During decode, generated tokens are looked up in th…

### Embedding Architectures

- **BERT-style Models**
  - BERT-style encoder-only models are the traditional architecture for text embeddings, producing a fixed-size vector by pooling the final hidden states of a bidirectional transforme…

### Production

- **Continuous Batching**
  - Continuous batching operates at the token level, swapping requests in and out of the batch as they complete individual tokens rather than waiting for a full batch to finish. This…
- **LoRA-Aware Routing**
  - LoRA fine-tune weights are small adapter layers loaded on top of a base model to specialize its behavior for a specific task or customer. A deployment serving many LoRA variants f…

## Needs a human look

- 4 archived items could not be placed

## Unplaced archived items

- Client Integration (`3RkQpvRGWh1Hp_qHlTiXX`): no matching graph node
- Asynchronous Inference (`LAD5cttwzdbMuWIv3XjG1`): no matching graph node
- Streaming and Protocol Support (`SGQCvuHAkg4TcJa_e2f-y`): no matching graph node
- Client Latency Overhead (`gOWGIllIIxhic1NNRfugq`): no matching graph node
