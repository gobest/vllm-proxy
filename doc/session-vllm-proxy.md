# LLM网关实现：拦截转发请求

**Session ID:** ses_092b038a4fferC24HEVN0H5zrV
**Created:** 2026/7/17 07:42:52
**Updated:** 2026/7/17 11:27:02

---

## User

帮我实现一个llm网关，能够拦截opencode发送给llm的原始请求，并转发给已注册的llm模型。

---

## Assistant (Plan · GLM-5 · 5.1s)

_Thinking:_

用户希望我帮助实现一个LLM网关，能够拦截opencode发送给LLM的原始请求，并转发给已注册的LLM模型。这是一个规划任务，我需要先了解：

1. 当前项目的结构和技术栈
2. opencode如何发送请求给LLM
3. 网关的核心功能需求

让我先探索当前的项目结构。

我来先探索项目结构和了解需求，然后制定实现计划。

**Tool: glob**

**Input:**
```json
{
  "pattern": "**/*"
}
```

**Output:**
```
No files found
```

**Tool: glob**

**Input:**
```json
{
  "pattern": "*.{json,toml,yaml,yml,md}"
}
```

**Output:**
```
No files found
```

---

## Assistant (Plan · GLM-5 · 4.1s)

_Thinking:_

项目目录是空的。这是一个全新的项目，我需要从头设计一个LLM网关。

让我先了解opencode如何发送请求给LLM，这样可以更好地设计网关。我可以通过查看opencode的文档或代码来了解。

项目目前是空的。让我先了解opencode与LLM的交互方式，以便设计合适的网关架构。

**Tool: webfetch**

**Input:**
```json
{
  "url": "https://opencode.ai",
  "format": "markdown"
}
```

**Output:**
```
OpenCode | The open source AI coding agent

[![OpenCode](data:image/svg+xml,%3csvg%20width='234'%20height='42'%20viewBox='0%200%20234%2042'%20fill='none'%20xmlns='http://www.w3.org/2000/svg'%3e%3cpath%20d='M18%2030H6V18H18V30Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M18%2012H6V30H18V12ZM24%2036H0V6H24V36Z'%20fill='%23656363'/%3e%3cpath%20d='M48%2030H36V18H48V30Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M36%2030H48V12H36V30ZM54%2036H36V42H30V6H54V36Z'%20fill='%23656363'/%3e%3cpath%20d='M84%2024V30H66V24H84Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M84%2024H66V30H84V36H60V6H84V24ZM66%2018H78V12H66V18Z'%20fill='%23656363'/%3e%3cpath%20d='M108%2036H96V18H108V36Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M108%2012H96V36H90V6H108V12ZM114%2036H108V12H114V36Z'%20fill='%23656363'/%3e%3cpath%20d='M144%2030H126V18H144V30Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M144%2012H126V30H144V36H120V6H144V12Z'%20fill='%23211E1E'/%3e%3cpath%20d='M168%2030H156V18H168V30Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M168%2012H156V30H168V12ZM174%2036H150V6H174V36Z'%20fill='%23211E1E'/%3e%3cpath%20d='M198%2030H186V18H198V30Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M198%2012H186V30H198V12ZM204%2036H180V6H198V0H204V36Z'%20fill='%23211E1E'/%3e%3cpath%20d='M234%2024V30H216V24H234Z'%20fill='%23CFCECD'/%3e%3cpath%20d='M216%2012V18H228V12H216ZM234%2024H216V30H234V36H210V6H234V24Z'%20fill='%23211E1E'/%3e%3c/svg%3e)![OpenCode](data:image/svg+xml,%3csvg%20width='234'%20height='42'%20viewBox='0%200%20234%2042'%20fill='none'%20xmlns='http://www.w3.org/2000/svg'%3e%3cpath%20d='M18%2030H6V18H18V30Z'%20fill='%234B4646'/%3e%3cpath%20d='M18%2012H6V30H18V12ZM24%2036H0V6H24V36Z'%20fill='%23B7B1B1'/%3e%3cpath%20d='M48%2030H36V18H48V30Z'%20fill='%234B4646'/%3e%3cpath%20d='M36%2030H48V12H36V30ZM54%2036H36V42H30V6H54V36Z'%20fill='%23B7B1B1'/%3e%3cpath%20d='M84%2024V30H66V24H84Z'%20fill='%234B4646'/%3e%3cpath%20d='M84%2024H66V30H84V36H60V6H84V24ZM66%2018H78V12H66V18Z'%20fill='%23B7B1B1'/%3e%3cpath%20d='M108%2036H96V18H108V36Z'%20fill='%234B4646'/%3e%3cpath%20d='M108%2012H96V36H90V6H108V12ZM114%2036H108V12H114V36Z'%20fill='%23B7B1B1'/%3e%3cpath%20d='M144%2030H126V18H144V30Z'%20fill='%234B4646'/%3e%3cpath%20d='M144%2012H126V30H144V36H120V6H144V12Z'%20fill='%23F1ECEC'/%3e%3cpath%20d='M168%2030H156V18H168V30Z'%20fill='%234B4646'/%3e%3cpath%20d='M168%2012H156V30H168V12ZM174%2036H150V6H174V36Z'%20fill='%23F1ECEC'/%3e%3cpath%20d='M198%2030H186V18H198V30Z'%20fill='%234B4646'/%3e%3cpath%20d='M198%2012H186V30H198V12ZM204%2036H180V6H198V0H204V36Z'%20fill='%23F1ECEC'/%3e%3cpath%20d='M234%2024V30H216V24H234Z'%20fill='%234B4646'/%3e%3cpath%20d='M216%2012V18H228V12H216ZM234%2024H216V30H234V36H210V6H234V24Z'%20fill='%23F1ECEC'/%3e%3c/svg%3e)](/)

-   [GitHub](https://github.com/anomalyco/opencode)
-   [Docs](/docs)
-   [Data](/data)
-   [Zen](/zen)
-   [Go](/go)
-   [Enterprise](/enterprise)
-   [Download](/download)

Open menu

New

Introducing tabs for desktop. Available on macOS, Windows, and Linux.[Download now](/download)[Download the desktop beta now](/download)

# The open source AI coding agent

Free models included or connect any model from any provider, including Claude, GPT, Gemini and more.

curlnpmbunbrewparu

curl -fsSL https://opencode.ai/install | bash

Your browser does not support the video tag.

### What is OpenCode?

OpenCode is an open source agent that helps you write code in your terminal, IDE, or desktop.

-   \[\*\]
    
    **LSP enabled** Automatically loads the right LSPs for the LLM
    
-   \[\*\]
    
    **Multi-session** Start multiple agents in parallel on the same project
    
-   \[\*\]
    
    **Share links** Share a link to any session for reference or to debug
    
-   \[\*\]
    
    **GitHub Copilot** Log in with GitHub to use your Copilot account
    
-   \[\*\]
    
    **ChatGPT Plus/Pro** Log in with OpenAI to use your ChatGPT Plus or Pro account
    
-   \[\*\]
    
    **Any model** 75+ LLM providers through Models.dev, including local models
    
-   \[\*\]
    
    **Any editor** Available as a terminal interface, desktop app, and IDE extension
    

[Read docs](/docs)

### The open source AI coding agent

\[\*\]

With over **160,000** GitHub stars, **900** contributors, and over **13,000** commits, OpenCode is used and trusted by over **7.5M** developers every month.

Fig 1.

**160K** GitHub Stars

Fig 2.

**900** Contributors

Fig 3.

**7.5M** Monthly Devs

### Built for privacy first

\[\*\]

OpenCode does not store any of your code or context data, so that it can operate in privacy sensitive environments. Learn more about [privacy](/docs/enterprise/).

### FAQ

-   What is OpenCode?
    
-   How do I use OpenCode?
    
-   Do I need extra AI subscriptions to use OpenCode?
    
-   Can I use my existing AI subscriptions with OpenCode?
    
-   Can I only use OpenCode in the terminal?
    
-   How much does OpenCode cost?
    
-   What about data and privacy?
    
-   Is OpenCode open source?
    

**Access reliable optimized models for coding agents**

Zen gives you access to a handpicked set of AI models that OpenCode has tested and benchmarked specifically for coding agents. No need to worry about inconsistent performance and quality across providers, use validated models that work.

[Learn about Zen](/zen)

### Be the first to know when we release new products

Join the waitlist for early access.

Subscribe

[GitHub \[160K\]](https://github.com/anomalyco/opencode)

[Docs](/docs)

[Changelog](/changelog)

[Discord](/discord)

[X](https://x.com/opencode)

©2026 [Anomaly](https://anoma.ly)[Brand](/brand)[Privacy](/legal/privacy-policy)[Terms](/legal/terms-of-service)

English

[**Introducing Tabs for Desktop**Organize your work and active sessions with tabs. Download the latest to get started.](/download)Dismiss desktop app announcement
```

---

## Assistant (Plan · GLM-5 · 2.3s)

_Thinking:_

让我查看opencode的文档，了解它如何与LLM交互的。

**Tool: webfetch**

**Input:**
```json
{
  "url": "https://opencode.ai/docs",
  "format": "markdown"
}
```

**Output:**
```
Intro | AI coding agent built for the terminalIntro | OpenCode     [Skip to content](#_top)

  [![](/docs/_astro/logo-dark.DOStV66V.svg) ![](/docs/_astro/logo-light.B0yzR0O5.svg) OpenCode](/docs/)

[app.header.home](/)[app.header.docs](/docs/)

[](https://github.com/anomalyco/opencode)[](https://opencode.ai/discord)

Search CtrlK

Cancel

-   [Intro](/docs/)
-   [Config](/docs/config/)
-   [Providers](/docs/providers/)
-   [Network](/docs/network/)
-   [Enterprise](/docs/enterprise/)
-   [Troubleshooting](/docs/troubleshooting/)
-   [Windows](/docs/windows-wsl)
-   Usage
    
    -   [Go](/docs/go/)
    -   [TUI](/docs/tui/)
    -   [CLI](/docs/cli/)
    -   [Web](/docs/web/)
    -   [IDE](/docs/ide/)
    -   [Zen](/docs/zen/)
    -   [Share](/docs/share/)
    -   [GitHub](/docs/github/)
    -   [GitLab](/docs/gitlab/)
    
-   Configure
    
    -   [Tools](/docs/tools/)
    -   [Rules](/docs/rules/)
    -   [Agents](/docs/agents/)
    -   [Models](/docs/models/)
    -   [Themes](/docs/themes/)
    -   [Keybinds](/docs/keybinds/)
    -   [Commands](/docs/commands/)
    -   [Formatters](/docs/formatters/)
    -   [Permissions](/docs/permissions/)
    -   [Policies](/docs/policies/)
    -   [LSP Servers](/docs/lsp/)
    -   [MCP servers](/docs/mcp-servers/)
    -   [ACP Support](/docs/acp/)
    -   [Agent Skills](/docs/skills/)
    -   [References](/docs/references/)
    -   [Custom Tools](/docs/custom-tools/)
    
-   Develop
    
    -   [SDK](/docs/sdk/)
    -   [Server](/docs/server/)
    -   [Plugins](/docs/plugins/)
    -   [Ecosystem](/docs/ecosystem/)
    

[GitHub](https://github.com/anomalyco/opencode)[Discord](https://opencode.ai/discord)

Select theme DarkLightAuto   Select language EnglishالعربيةBosanskiDanskDeutschEspañolFrançaisItaliano日本語한국어Norsk BokmålPolskiPortuguês (Brasil)РусскийไทยTürkçe简体中文繁體中文

On this page

-   [Overview](#_top)
-   [Install](#install)
-   [Configure](#configure)
-   [Initialize](#initialize)
-   [Usage](#usage)
    -   [Ask questions](#ask-questions)
    -   [Add features](#add-features)
    -   [Make changes](#make-changes)
    -   [Undo changes](#undo-changes)
-   [Share](#share)
-   [Customize](#customize)

## On this page

-   [Overview](#_top)
-   [Install](#install)
-   [Configure](#configure)
-   [Initialize](#initialize)
-   [Usage](#usage)
    -   [Ask questions](#ask-questions)
    -   [Add features](#add-features)
    -   [Make changes](#make-changes)
    -   [Undo changes](#undo-changes)
-   [Share](#share)
-   [Customize](#customize)

# Intro

Get started with OpenCode.

[**OpenCode**](/) is an open source AI coding agent. It’s available as a terminal-based interface, desktop app, or IDE extension.

![OpenCode TUI with the opencode theme](/docs/_astro/screenshot.CQjBbRyJ_1dLadc.webp)

Let’s get started.

---

#### [Prerequisites](#prerequisites)

To use OpenCode in your terminal, you’ll need:

1.  A modern terminal emulator like:
    
    -   [WezTerm](https://wezterm.org), cross-platform
    -   [Alacritty](https://alacritty.org), cross-platform
    -   [Ghostty](https://ghostty.org), Linux and macOS
    -   [Kitty](https://sw.kovidgoyal.net/kitty/), Linux and macOS
2.  API keys for the LLM providers you want to use.
    

---

## [Install](#install)

The easiest way to install OpenCode is through the install script.

Terminal window

```
curl -fsSL https://opencode.ai/install | bash
```

You can also install it with the following commands:

-   **Using Node.js**
    
    -   [npm](#tab-panel-0)
    -   [Bun](#tab-panel-1)
    -   [pnpm](#tab-panel-2)
    -   [Yarn](#tab-panel-3)
    
    Terminal window
    
    ```
    npm install -g opencode-ai
    ```
    
    Terminal window
    
    ```
    bun install -g opencode-ai
    ```
    
    Terminal window
    
    ```
    pnpm install -g opencode-ai
    ```
    
    Terminal window
    
    ```
    yarn global add opencode-ai
    ```
    
-   **Using Homebrew on macOS and Linux**
    
    Terminal window
    
    ```
    brew install anomalyco/tap/opencode
    ```
    
    > We recommend using the OpenCode tap for the most up to date releases. The official `brew install opencode` formula is maintained by the Homebrew team and is updated less frequently.
    
-   **Installing on Arch Linux**
    
    Terminal window
    
    ```
    sudo pacman -S opencode           # Arch Linux (Stable)paru -S opencode-bin              # Arch Linux (Latest from AUR)
    ```
    

#### [Windows](#windows)

Recommended: Use WSL

For the best experience on Windows, we recommend using [Windows Subsystem for Linux (WSL)](/docs/windows-wsl). It provides better performance and full compatibility with OpenCode’s features.

-   **Using Chocolatey**
    
    Terminal window
    
    ```
    choco install opencode
    ```
    
-   **Using Scoop**
    
    Terminal window
    
    ```
    scoop install opencode
    ```
    
-   **Using NPM**
    
    Terminal window
    
    ```
    npm install -g opencode-ai
    ```
    
-   **Using Mise**
    
    Terminal window
    
    ```
    mise use -g github:anomalyco/opencode
    ```
    
-   **Using Docker**
    
    Terminal window
    
    ```
    docker run -it --rm ghcr.io/anomalyco/opencode
    ```
    

Support for installing OpenCode on Windows using Bun is currently in progress.

You can also grab the binary from the [Releases](https://github.com/anomalyco/opencode/releases).

---

## [Configure](#configure)

With OpenCode you can use any LLM provider by configuring their API keys.

If you are new to using LLM providers, we recommend using [OpenCode Zen](/docs/zen). It’s a curated list of models that have been tested and verified by the OpenCode team.

1.  Run the `/connect` command in the TUI, select opencode, and head to [opencode.ai/auth](https://opencode.ai/auth).
    
    ```
    /connect
    ```
    
2.  Sign in, add your billing details, and copy your API key.
    
3.  Paste your API key.
    
    ```
    ┌ API key││└ enter
    ```
    

Alternatively, you can select one of the other providers. [Learn more](/docs/providers#directory).

---

## [Initialize](#initialize)

Now that you’ve configured a provider, you can navigate to a project that you want to work on.

Terminal window

```
cd /path/to/project
```

And run OpenCode.

Terminal window

```
opencode
```

Next, initialize OpenCode for the project by running the following command.

```
/init
```

This will get OpenCode to analyze your project and create an `AGENTS.md` file in the project root.

Tip

You should commit your project’s `AGENTS.md` file to Git.

This helps OpenCode understand the project structure and the coding patterns used.

---

## [Usage](#usage)

You are now ready to use OpenCode to work on your project. Feel free to ask it anything!

If you are new to using an AI coding agent, here are some examples that might help.

---

### [Ask questions](#ask-questions)

You can ask OpenCode to explain the codebase to you.

Tip

Use the `@` key to fuzzy search for files in the project.

```
How is authentication handled in @packages/functions/src/api/index.ts
```

This is helpful if there’s a part of the codebase that you didn’t work on.

---

### [Add features](#add-features)

You can ask OpenCode to add new features to your project. Though we first recommend asking it to create a plan.

1.  **Create a plan**
    
    OpenCode has a *Plan mode* that disables its ability to make changes and instead suggest *how* it’ll implement the feature.
    
    Switch to it using the **Tab** key. You’ll see an indicator for this in the lower right corner.
    
    ```
    <TAB>
    ```
    
    Now let’s describe what we want it to do.
    
    ```
    When a user deletes a note, we'd like to flag it as deleted in the database.Then create a screen that shows all the recently deleted notes.From this screen, the user can undelete a note or permanently delete it.
    ```
    
    You want to give OpenCode enough details to understand what you want. It helps to talk to it like you are talking to a junior developer on your team.
    
    Tip
    
    Give OpenCode plenty of context and examples to help it understand what you want.
    
2.  **Iterate on the plan**
    
    Once it gives you a plan, you can give it feedback or add more details.
    
    ```
    We'd like to design this new screen using a design I've used before.[Image #1] Take a look at this image and use it as a reference.
    ```
    
    Tip
    
    Drag and drop images into the terminal to add them to the prompt.
    
    OpenCode can scan any images you give it and add them to the prompt. You can do this by dragging and dropping an image into the terminal.
    
3.  **Build the feature**
    
    Once you feel comfortable with the plan, switch back to *Build mode* by hitting the **Tab** key again.
    
    ```
    <TAB>
    ```
    
    And asking it to make the changes.
    
    ```
    Sounds good! Go ahead and make the changes.
    ```
    

---

### [Make changes](#make-changes)

For more straightforward changes, you can ask OpenCode to directly build it without having to review the plan first.

```
We need to add authentication to the /settings route. Take a look at how this ishandled in the /notes route in @packages/functions/src/notes.ts and implementthe same logic in @packages/functions/src/settings.ts
```

You want to make sure you provide a good amount of detail so OpenCode makes the right changes.

---

### [Undo changes](#undo-changes)

Let’s say you ask OpenCode to make some changes.

```
Can you refactor the function in @packages/functions/src/api/index.ts?
```

But you realize that it is not what you wanted. You **can undo** the changes using the `/undo` command.

```
/undo
```

OpenCode will now revert the changes you made and show your original message again.

```
Can you refactor the function in @packages/functions/src/api/index.ts?
```

From here you can tweak the prompt and ask OpenCode to try again.

Tip

You can run `/undo` multiple times to undo multiple changes.

Or you **can redo** the changes using the `/redo` command.

```
/redo
```

---

## [Share](#share)

The conversations that you have with OpenCode can be [shared with your team](/docs/share).

```
/share
```

This will create a link to the current conversation and copy it to your clipboard.

Note

Conversations are not shared by default.

Here’s an [example conversation](https://opencode.ai/s/4XP1fce5) with OpenCode.

---

## [Customize](#customize)

And that’s it! You are now a pro at using OpenCode.

To make it your own, we recommend [picking a theme](/docs/themes), [customizing the keybinds](/docs/keybinds), [configuring code formatters](/docs/formatters), [creating custom commands](/docs/commands), or playing around with the [OpenCode config](/docs/config).

[Edit page](https://github.com/anomalyco/opencode/edit/dev/packages/web/src/content/docs/index.mdx)[Found a bug? Open an issue](https://github.com/anomalyco/opencode/issues/new)[Join our Discord community](https://opencode.ai/discord) Select language EnglishالعربيةBosanskiDanskDeutschEspañolFrançaisItaliano日本語한국어Norsk BokmålPolskiPortuguês (Brasil)РусскийไทยTürkçe简体中文繁體中文 

© [Anomaly](https://anoma.ly)

Last updated: Jul 16, 2026
```

---

## Assistant (Plan · GLM-5 · 3.0s)

_Thinking:_

让我查看providers和config文档，了解opencode如何配置LLM provider。

**Tool: webfetch**

**Input:**
```json
{
  "format": "markdown",
  "url": "https://opencode.ai/docs/providers/"
}
```

**Output:**
```
Providers | OpenCode     [Skip to content](#_top)

  [![](/docs/_astro/logo-dark.DOStV66V.svg) ![](/docs/_astro/logo-light.B0yzR0O5.svg) OpenCode](/docs/)

[app.header.home](/)[app.header.docs](/docs/)

[](https://github.com/anomalyco/opencode)[](https://opencode.ai/discord)

Search CtrlK

Cancel

-   [Intro](/docs/)
-   [Config](/docs/config/)
-   [Providers](/docs/providers/)
-   [Network](/docs/network/)
-   [Enterprise](/docs/enterprise/)
-   [Troubleshooting](/docs/troubleshooting/)
-   [Windows](/docs/windows-wsl)
-   Usage
    
    -   [Go](/docs/go/)
    -   [TUI](/docs/tui/)
    -   [CLI](/docs/cli/)
    -   [Web](/docs/web/)
    -   [IDE](/docs/ide/)
    -   [Zen](/docs/zen/)
    -   [Share](/docs/share/)
    -   [GitHub](/docs/github/)
    -   [GitLab](/docs/gitlab/)
    
-   Configure
    
    -   [Tools](/docs/tools/)
    -   [Rules](/docs/rules/)
    -   [Agents](/docs/agents/)
    -   [Models](/docs/models/)
    -   [Themes](/docs/themes/)
    -   [Keybinds](/docs/keybinds/)
    -   [Commands](/docs/commands/)
    -   [Formatters](/docs/formatters/)
    -   [Permissions](/docs/permissions/)
    -   [Policies](/docs/policies/)
    -   [LSP Servers](/docs/lsp/)
    -   [MCP servers](/docs/mcp-servers/)
    -   [ACP Support](/docs/acp/)
    -   [Agent Skills](/docs/skills/)
    -   [References](/docs/references/)
    -   [Custom Tools](/docs/custom-tools/)
    
-   Develop
    
    -   [SDK](/docs/sdk/)
    -   [Server](/docs/server/)
    -   [Plugins](/docs/plugins/)
    -   [Ecosystem](/docs/ecosystem/)
    

[GitHub](https://github.com/anomalyco/opencode)[Discord](https://opencode.ai/discord)

Select theme DarkLightAuto   Select language EnglishالعربيةBosanskiDanskDeutschEspañolFrançaisItaliano日本語한국어Norsk BokmålPolskiPortuguês (Brasil)РусскийไทยTürkçe简体中文繁體中文

On this page

-   [Overview](#_top)
    -   [Credentials](#credentials)
    -   [Config](#config)
-   [OpenCode Zen](#opencode-zen)
-   [OpenCode Go](#opencode-go)
-   [Directory](#directory)
    -   [302.AI](#302ai)
    -   [Amazon Bedrock](#amazon-bedrock)
    -   [Anthropic](#anthropic)
    -   [Atomic Chat](#atomic-chat)
    -   [Azure OpenAI](#azure-openai)
    -   [Azure Cognitive Services](#azure-cognitive-services)
    -   [Baseten](#baseten)
    -   [Cerebras](#cerebras)
    -   [Cloudflare AI Gateway](#cloudflare-ai-gateway)
    -   [Cloudflare Workers AI](#cloudflare-workers-ai)
    -   [Cortecs](#cortecs)
    -   [DeepSeek](#deepseek)
    -   [Deep Infra](#deep-infra)
    -   [DigitalOcean](#digitalocean)
    -   [FrogBot](#frogbot)
    -   [Fireworks AI](#fireworks-ai)
    -   [GitLab Duo](#gitlab-duo)
    -   [GitHub Copilot](#github-copilot)
    -   [GMI Cloud](#gmi-cloud)
    -   [Google Vertex AI](#google-vertex-ai)
    -   [Groq](#groq)
    -   [Hugging Face](#hugging-face)
    -   [Helicone](#helicone)
    -   [llama.cpp](#llamacpp)
    -   [IO.NET](#ionet)
    -   [LM Studio](#lm-studio)
    -   [Moonshot AI](#moonshot-ai)
    -   [MiniMax](#minimax)
    -   [NVIDIA](#nvidia)
    -   [Nebius Token Factory](#nebius-token-factory)
    -   [Ollama](#ollama)
    -   [Ollama Cloud](#ollama-cloud)
    -   [OpenAI](#openai)
    -   [OpenCode Zen](#opencode-zen-1)
    -   [OpenRouter](#openrouter)
    -   [LLM Gateway](#llm-gateway)
    -   [SAP AI Core](#sap-ai-core)
    -   [STACKIT](#stackit)
    -   [OVHcloud AI Endpoints](#ovhcloud-ai-endpoints)
    -   [Scaleway](#scaleway)
    -   [Snowflake Cortex](#snowflake-cortex)
    -   [Together AI](#together-ai)
    -   [Venice AI](#venice-ai)
    -   [Vercel AI Gateway](#vercel-ai-gateway)
    -   [xAI](#xai)
    -   [Z.AI](#zai)
    -   [ZenMux](#zenmux)
-   [Custom provider](#custom-provider)
-   [Troubleshooting](#troubleshooting)

## On this page

-   [Overview](#_top)
    -   [Credentials](#credentials)
    -   [Config](#config)
-   [OpenCode Zen](#opencode-zen)
-   [OpenCode Go](#opencode-go)
-   [Directory](#directory)
    -   [302.AI](#302ai)
    -   [Amazon Bedrock](#amazon-bedrock)
    -   [Anthropic](#anthropic)
    -   [Atomic Chat](#atomic-chat)
    -   [Azure OpenAI](#azure-openai)
    -   [Azure Cognitive Services](#azure-cognitive-services)
    -   [Baseten](#baseten)
    -   [Cerebras](#cerebras)
    -   [Cloudflare AI Gateway](#cloudflare-ai-gateway)
    -   [Cloudflare Workers AI](#cloudflare-workers-ai)
    -   [Cortecs](#cortecs)
    -   [DeepSeek](#deepseek)
    -   [Deep Infra](#deep-infra)
    -   [DigitalOcean](#digitalocean)
    -   [FrogBot](#frogbot)
    -   [Fireworks AI](#fireworks-ai)
    -   [GitLab Duo](#gitlab-duo)
    -   [GitHub Copilot](#github-copilot)
    -   [GMI Cloud](#gmi-cloud)
    -   [Google Vertex AI](#google-vertex-ai)
    -   [Groq](#groq)
    -   [Hugging Face](#hugging-face)
    -   [Helicone](#helicone)
    -   [llama.cpp](#llamacpp)
    -   [IO.NET](#ionet)
    -   [LM Studio](#lm-studio)
    -   [Moonshot AI](#moonshot-ai)
    -   [MiniMax](#minimax)
    -   [NVIDIA](#nvidia)
    -   [Nebius Token Factory](#nebius-token-factory)
    -   [Ollama](#ollama)
    -   [Ollama Cloud](#ollama-cloud)
    -   [OpenAI](#openai)
    -   [OpenCode Zen](#opencode-zen-1)
    -   [OpenRouter](#openrouter)
    -   [LLM Gateway](#llm-gateway)
    -   [SAP AI Core](#sap-ai-core)
    -   [STACKIT](#stackit)
    -   [OVHcloud AI Endpoints](#ovhcloud-ai-endpoints)
    -   [Scaleway](#scaleway)
    -   [Snowflake Cortex](#snowflake-cortex)
    -   [Together AI](#together-ai)
    -   [Venice AI](#venice-ai)
    -   [Vercel AI Gateway](#vercel-ai-gateway)
    -   [xAI](#xai)
    -   [Z.AI](#zai)
    -   [ZenMux](#zenmux)
-   [Custom provider](#custom-provider)
-   [Troubleshooting](#troubleshooting)

# Providers

Using any LLM provider in OpenCode.

OpenCode uses the [AI SDK](https://ai-sdk.dev/) and [Models.dev](https://models.dev) to support **75+ LLM providers** and it supports running local models.

To add a provider you need to:

1.  Add the API keys for the provider using the `/connect` command.
2.  Configure the provider in your OpenCode config.

---

### [Credentials](#credentials)

When you add a provider’s API keys with the `/connect` command, they are stored in `~/.local/share/opencode/auth.json`.

---

### [Config](#config)

You can customize the providers through the `provider` section in your OpenCode config.

---

#### [Base URL](#base-url)

You can customize the base URL for any provider by setting the `baseURL` option. This is useful when using proxy services or custom endpoints.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "anthropic": {      "options": {        "baseURL": "https://api.anthropic.com/v1"      }    }  }}
```

---

#### [Hiding models](#hiding-models)

You can hide specific models from the `/models` picker for a provider using the `blacklist` option. This is useful when a provider exposes models you don’t want to use or select.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "anthropic": {      "blacklist": ["claude-opus-4-20250514"]    }  }}
```

The inverse `whitelist` option hides every model except the ones listed.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "anthropic": {      "whitelist": ["claude-sonnet-4-20250514"]    }  }}
```

Both options take an array of model IDs — the same IDs shown in the `/models` picker.

-   `blacklist` removes the listed models from the picker.
-   `whitelist` keeps only the listed models and hides the rest.
-   You can combine them: `whitelist` narrows the set, then `blacklist` removes entries from it.

---

## [OpenCode Zen](#opencode-zen)

OpenCode Zen is a list of models provided by the OpenCode team that have been tested and verified to work well with OpenCode. [Learn more](/docs/zen).

Tip

If you are new, we recommend starting with OpenCode Zen.

1.  Run the `/connect` command in the TUI, select `OpenCode Zen`, and head to [opencode.ai/auth](https://opencode.ai/zen).
    
    ```
    /connect
    ```
    
2.  Sign in, add your billing details, and copy your API key.
    
3.  Paste your API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run `/models` in the TUI to see the list of models we recommend.
    
    ```
    /models
    ```
    

It works like any other provider in OpenCode and is completely optional to use.

---

## [OpenCode Go](#opencode-go)

OpenCode Go is a low cost subscription plan that provides reliable access to popular open coding models provided by the OpenCode team that have been tested and verified to work well with OpenCode.

1.  Run the `/connect` command in the TUI, select `OpenCode Go`, and head to [opencode.ai/auth](https://opencode.ai/zen).
    
    ```
    /connect
    ```
    
2.  Sign in, add your billing details, and copy your API key.
    
3.  Paste your API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run `/models` in the TUI to see the list of models we recommend.
    
    ```
    /models
    ```
    

It works like any other provider in OpenCode and is completely optional to use.

---

## [Directory](#directory)

Let’s look at some of the providers in detail. If you’d like to add a provider to the list, feel free to open a PR.

Note

Don’t see a provider here? Submit a PR.

---

### [302.AI](#302ai)

1.  Head over to the [302.AI console](https://302.ai/), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **302.AI**.
    
    ```
    /connect
    ```
    
3.  Enter your 302.AI API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

---

### [Amazon Bedrock](#amazon-bedrock)

To use Amazon Bedrock with OpenCode:

1.  Head over to the **Model catalog** in the Amazon Bedrock console and request access to the models you want.
    
    Tip
    
    You need to have access to the model you want in Amazon Bedrock.
    
2.  **Configure authentication** using one of the following methods:
    
    ---
    
    #### [Environment Variables (Quick Start)](#environment-variables-quick-start)
    
    Set one of these environment variables while running opencode:
    
    Terminal window
    
    ```
    # Option 1: Using AWS access keysAWS_ACCESS_KEY_ID=XXX AWS_SECRET_ACCESS_KEY=YYY opencode
    # Option 2: Using named AWS profileAWS_PROFILE=my-profile opencode
    # Option 3: Using Bedrock bearer tokenAWS_BEARER_TOKEN_BEDROCK=XXX opencode
    ```
    
    Or add them to your bash profile:
    
    ~/.bash\_profile
    
    ```
    export AWS_PROFILE=my-dev-profileexport AWS_REGION=us-east-1
    ```
    
    ---
    
    #### [Configuration File (Recommended)](#configuration-file-recommended)
    
    For project-specific or persistent configuration, use `opencode.json`:
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "amazon-bedrock": {      "options": {        "region": "us-east-1",        "profile": "my-aws-profile"      }    }  }}
    ```
    
    **Available options:**
    
    -   `region` - AWS region (e.g., `us-east-1`, `eu-west-1`)
    -   `profile` - AWS named profile from `~/.aws/credentials`
    -   `endpoint` - Custom endpoint URL for VPC endpoints (alias for generic `baseURL` option)
    
    Tip
    
    Configuration file options take precedence over environment variables.
    
    ---
    
    #### [Advanced: VPC Endpoints](#advanced-vpc-endpoints)
    
    If you’re using VPC endpoints for Bedrock:
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "amazon-bedrock": {      "options": {        "region": "us-east-1",        "profile": "production",        "endpoint": "https://bedrock-runtime.us-east-1.vpce-xxxxx.amazonaws.com"      }    }  }}
    ```
    
    Note
    
    The `endpoint` option is an alias for the generic `baseURL` option, using AWS-specific terminology. If both `endpoint` and `baseURL` are specified, `endpoint` takes precedence.
    
    ---
    
    #### [Authentication Methods](#authentication-methods)
    
    -   **`AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY`**: Create an IAM user and generate access keys in the AWS Console
    -   **`AWS_PROFILE`**: Use named profiles from `~/.aws/credentials`. First configure with `aws configure --profile my-profile` or `aws sso login`
    -   **`AWS_BEARER_TOKEN_BEDROCK`**: Generate long-term API keys from the Amazon Bedrock console
    -   **`AWS_WEB_IDENTITY_TOKEN_FILE` / `AWS_ROLE_ARN`**: For EKS IRSA (IAM Roles for Service Accounts) or other Kubernetes environments with OIDC federation. These environment variables are automatically injected by Kubernetes when using service account annotations.
    
    ---
    
    #### [Authentication Precedence](#authentication-precedence)
    
    Amazon Bedrock uses the following authentication priority:
    
    1.  **Bearer Token** - `AWS_BEARER_TOKEN_BEDROCK` environment variable or token from `/connect` command
    2.  **AWS Credential Chain** - Profile, access keys, shared credentials, IAM roles, Web Identity Tokens (EKS IRSA), instance metadata
    
    Note
    
    When a bearer token is set (via `/connect` or `AWS_BEARER_TOKEN_BEDROCK`), it takes precedence over all AWS credential methods including configured profiles.
    
3.  Run the `/models` command to select the model you want.
    
    ```
    /models
    ```
    

Note

For custom inference profiles, use the model and provider name in the key and set the `id` property to the arn. This ensures correct caching.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "amazon-bedrock": {      // ...      "models": {        "anthropic-claude-sonnet-4.5": {          "id": "arn:aws:bedrock:us-east-1:xxx:application-inference-profile/yyy"        }      }    }  }}
```

---

### [Anthropic](#anthropic)

1.  Once you’ve signed up, run the `/connect` command and select Anthropic.
    
    ```
    /connect
    ```
    
2.  Here you can select the **Claude Pro/Max** option and it’ll open your browser and ask you to authenticate.
    
    ```
    ┌ Select auth method││ Manually enter API Key└
    ```
    
3.  Now all the Anthropic models should be available when you use the `/models` command.
    
    ```
    /models
    ```
    

There are plugins that allow you to use your Claude Pro/Max models with OpenCode. Anthropic explicitly prohibits this.

Previous versions of OpenCode came bundled with these plugins but that is no longer the case as of 1.3.0

Other companies support freedom of choice with developer tooling - you can use the following subscriptions in OpenCode with zero setup:

-   ChatGPT Plus
-   Github Copilot
-   Gitlab Duo

---

### [Atomic Chat](#atomic-chat)

You can configure opencode to use local models through [Atomic Chat](https://atomic.chat), a desktop application that runs local LLMs behind an OpenAI-compatible API server (default endpoint `http://127.0.0.1:1337/v1`).

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "atomic-chat": {      "npm": "@ai-sdk/openai-compatible",      "name": "Atomic Chat (local)",      "options": {        "baseURL": "http://127.0.0.1:1337/v1"      },      "models": {        "<your-model-id>": {          "name": "<your-model-name>"        }      }    }  }}
```

In this example:

-   `atomic-chat` is the custom provider ID. This can be any string you want.
-   `npm` specifies the package to use for this provider. Here, `@ai-sdk/openai-compatible` is used for any OpenAI-compatible API.
-   `name` is the display name for the provider in the UI.
-   `options.baseURL` is the endpoint for the local server. Change the host and port to match your Atomic Chat setup.
-   `models` is a map of model IDs to their display names. Each ID must match the `id` returned by `GET /v1/models` — run `curl http://127.0.0.1:1337/v1/models` to list the ids currently loaded in Atomic Chat.

Tip

If tool calls aren’t working well, pick a loaded model with strong tool-calling support (for example, a Qwen-Coder or DeepSeek-Coder variant).

---

### [Azure OpenAI](#azure-openai)

Note

If you encounter “I’m sorry, but I cannot assist with that request” errors, try changing the content filter from **DefaultV2** to **Default** in your Azure resource.

1.  Head over to the [Azure portal](https://portal.azure.com/) and create an **Azure OpenAI** resource. You’ll need:
    
    -   **Resource name**: This becomes part of your API endpoint (`https://RESOURCE_NAME.openai.azure.com/`)
    -   **API key**: Either `KEY 1` or `KEY 2` from your resource
2.  Go to [Azure AI Foundry](https://ai.azure.com/) and deploy a model.
    
    Note
    
    The deployment name must match the model name for opencode to work properly.
    
3.  Run the `/connect` command and search for **Azure**.
    
    ```
    /connect
    ```
    
4.  Enter your API key.
    
    ```
    ┌ API key││└ enter
    ```
    
5.  Set your resource name as an environment variable:
    
    Terminal window
    
    ```
    AZURE_RESOURCE_NAME=XXX opencode
    ```
    
    Or add it to your bash profile:
    
    ~/.bash\_profile
    
    ```
    export AZURE_RESOURCE_NAME=XXX
    ```
    
6.  Run the `/models` command to select your deployed model.
    
    ```
    /models
    ```
    

---

### [Azure Cognitive Services](#azure-cognitive-services)

1.  Head over to the [Azure portal](https://portal.azure.com/) and create an **Azure OpenAI** resource. You’ll need:
    
    -   **Resource name**: This becomes part of your API endpoint (`https://AZURE_COGNITIVE_SERVICES_RESOURCE_NAME.cognitiveservices.azure.com/`)
    -   **API key**: Either `KEY 1` or `KEY 2` from your resource
2.  Go to [Azure AI Foundry](https://ai.azure.com/) and deploy a model.
    
    Note
    
    The deployment name must match the model name for opencode to work properly.
    
3.  Run the `/connect` command and search for **Azure Cognitive Services**.
    
    ```
    /connect
    ```
    
4.  Enter your API key.
    
    ```
    ┌ API key││└ enter
    ```
    
5.  Set your resource name as an environment variable:
    
    Terminal window
    
    ```
    AZURE_COGNITIVE_SERVICES_RESOURCE_NAME=XXX opencode
    ```
    
    Or add it to your bash profile:
    
    ~/.bash\_profile
    
    ```
    export AZURE_COGNITIVE_SERVICES_RESOURCE_NAME=XXX
    ```
    
6.  Run the `/models` command to select your deployed model.
    
    ```
    /models
    ```
    

---

### [Baseten](#baseten)

1.  Head over to the [Baseten](https://app.baseten.co/), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **Baseten**.
    
    ```
    /connect
    ```
    
3.  Enter your Baseten API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

---

### [Cerebras](#cerebras)

1.  Head over to the [Cerebras console](https://inference.cerebras.ai/), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **Cerebras**.
    
    ```
    /connect
    ```
    
3.  Enter your Cerebras API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Qwen 3 Coder 480B*.
    
    ```
    /models
    ```
    

---

### [Cloudflare AI Gateway](#cloudflare-ai-gateway)

Cloudflare AI Gateway lets you access models from OpenAI, Anthropic, Workers AI, and more through a unified endpoint. With [Unified Billing](https://developers.cloudflare.com/ai-gateway/features/unified-billing/) you don’t need separate API keys for each provider.

1.  Head over to the [Cloudflare dashboard](https://dash.cloudflare.com/), navigate to **AI** > **AI Gateway**, and create a new gateway. Note your **Account ID** and **Gateway ID**.
    
2.  Run the `/connect` command and search for **Cloudflare AI Gateway**.
    
    ```
    /connect
    ```
    
3.  Enter your **Account ID** when prompted.
    
    ```
    ┌ Enter your Cloudflare Account ID││└ enter
    ```
    
4.  Enter your **Gateway ID** when prompted.
    
    ```
    ┌ Enter your Cloudflare AI Gateway ID││└ enter
    ```
    
5.  Enter your **Cloudflare API token**.
    
    ```
    ┌ Gateway API token││└ enter
    ```
    
6.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    
    You can also add models through your opencode config.
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "cloudflare-ai-gateway": {      "models": {        "openai/gpt-4o": {},        "anthropic/claude-sonnet-4": {}      }    }  }}
    ```
    
    Alternatively, you can set environment variables instead of using `/connect`.
    
    ~/.bash\_profile
    
    ```
    export CLOUDFLARE_ACCOUNT_ID=your-32-character-account-idexport CLOUDFLARE_GATEWAY_ID=your-gateway-idexport CLOUDFLARE_API_TOKEN=your-api-token
    ```
    

---

### [Cloudflare Workers AI](#cloudflare-workers-ai)

Cloudflare Workers AI lets you run AI models on Cloudflare’s global network directly via REST API, with no separate provider accounts needed for supported models.

1.  Head over to the [Cloudflare dashboard](https://dash.cloudflare.com/), navigate to **Workers AI**, and select **Use REST API** to get your **Account ID** and create an API token.
    
2.  Run the `/connect` command and search for **Cloudflare Workers AI**.
    
    ```
    /connect
    ```
    
3.  Enter your **Account ID** when prompted.
    
    ```
    ┌ Enter your Cloudflare Account ID││└ enter
    ```
    
4.  Enter your **Cloudflare API key**.
    
    ```
    ┌ API key││└ enter
    ```
    
5.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    
    Alternatively, you can set environment variables instead of using `/connect`.
    
    ~/.bash\_profile
    
    ```
    export CLOUDFLARE_ACCOUNT_ID=your-32-character-account-idexport CLOUDFLARE_API_KEY=your-api-token
    ```
    

---

### [Cortecs](#cortecs)

1.  Head over to the [Cortecs console](https://cortecs.ai/), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **Cortecs**.
    
    ```
    /connect
    ```
    
3.  Enter your Cortecs API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Kimi K2 Instruct*.
    
    ```
    /models
    ```
    

---

### [DeepSeek](#deepseek)

1.  Head over to the [DeepSeek console](https://platform.deepseek.com/), create an account, and click **Create new API key**.
    
2.  Run the `/connect` command and search for **DeepSeek**.
    
    ```
    /connect
    ```
    
3.  Enter your DeepSeek API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a DeepSeek model like *DeepSeek V4 Pro*.
    
    ```
    /models
    ```
    

---

### [Deep Infra](#deep-infra)

1.  Head over to the [Deep Infra dashboard](https://deepinfra.com/dash), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **Deep Infra**.
    
    ```
    /connect
    ```
    
3.  Enter your Deep Infra API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

---

### [DigitalOcean](#digitalocean)

DigitalOcean’s [Inference Engine](https://docs.digitalocean.com/products/inference/) provides access to open models like GPT-OSS, Llama, Qwen, and DeepSeek, plus custom [Inference Routers](https://docs.digitalocean.com/products/genai-platform/concepts/inference-routers/) that route each request to the cheapest, fastest, or best-fit model for a task.

OpenCode supports two authentication methods:

-   **OAuth (Recommended)** — Sign in to your DigitalOcean account; OpenCode uses your DigitalOcean API token directly for inference and discovers your Inference Routers.
-   **Model Access Key** — Paste an existing key from the DigitalOcean console.

#### [OAuth (Recommended)](#oauth-recommended)

1.  Run the `/connect` command and search for **DigitalOcean**.
    
    ```
    /connect
    ```
    
2.  Select **Login with DigitalOcean**.
    
    ```
    ┌ Select auth method││ Login with DigitalOcean│ Paste Model Access Key└
    ```
    
3.  Your browser opens to authorize OpenCode. Sign in and approve.
    
    Note
    
    OpenCode requests `genai:read` and `inference:query` OAuth scopes. Your DigitalOcean API token is used directly for inference — no separate Model Access Key is created.
    
    Note
    
    Inference Routers only appear in the model picker after OAuth. Pasting a Model Access Key manually does not discover routers.
    
4.  Run the `/models` command. Your Inference Routers appear as the format `router:` in the model selection.
    
    ```
    /models
    ```
    
5.  To pick up newly created Inference Routers, re-run `/connect` and select **DigitalOcean** again.
    

#### [Using a Model Access Key](#using-a-model-access-key)

If you’d rather paste a key directly:

1.  Head over to the **Manage** page in the Inference section of the [DigitalOcean console](https://cloud.digitalocean.com/) and create a new key.
    
2.  Run the `/connect` command and select **DigitalOcean**, then **Paste Model Access Key**.
    
    ```
    ┌ Enter your DigitalOcean Model Access Key││└ enter
    ```
    
    Note
    
    Inference Routers are not auto-discovered with this method. To surface them in the model picker, sign in via OAuth instead.
    
3.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

#### [Environment Variable](#environment-variable)

Alternatively, set your Model Access Key as an environment variable.

```
export DIGITALOCEAN_ACCESS_TOKEN=your-model-access-key
```

#### [Inference Routers](#inference-routers)

Inference Routers let you define a routing policy across multiple models — picking the cheapest, fastest, or most appropriate model per request based on the task. After OAuth, OpenCode surfaces each router as `router:<router-name>` in the model picker.

Selecting a router model is a drop-in replacement for any other model — OpenCode forwards your request and DigitalOcean picks the underlying model based on your router’s policy. Learn more about [Inference Routers](https://docs.digitalocean.com/products/inference/how-to/use-inference-router/)

---

### [FrogBot](#frogbot)

1.  Head over to the [FrogBot dashboard](https://app.frogbot.ai/signup), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **FrogBot**.
    
    ```
    /connect
    ```
    
3.  Enter your FrogBot API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

---

### [Fireworks AI](#fireworks-ai)

1.  Head over to the [Fireworks AI console](https://app.fireworks.ai/), create an account, and click **Create API Key**.
    
2.  Run the `/connect` command and search for **Fireworks AI**.
    
    ```
    /connect
    ```
    
3.  Enter your Fireworks AI API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Kimi K2 Instruct*.
    
    ```
    /models
    ```
    

---

### [GitLab Duo](#gitlab-duo)

Experimental

GitLab Duo support in OpenCode is experimental. Features, configuration, and behavior may change in future releases.

OpenCode integrates with the [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/), providing AI-powered agentic chat with native tool calling capabilities.

License requirements

GitLab Duo Agent Platform requires a **Premium** or **Ultimate** GitLab subscription. It is available on GitLab.com and GitLab Self-Managed. See [GitLab Duo Agent Platform prerequisites](https://docs.gitlab.com/user/duo_agent_platform/#prerequisites) for full requirements.

1.  Run the `/connect` command and select GitLab.
    
    ```
    /connect
    ```
    
2.  Choose your authentication method:
    
    ```
    ┌ Select auth method││ OAuth (Recommended)│ Personal Access Token└
    ```
    
    #### [Using OAuth (Recommended)](#using-oauth-recommended)
    
    Select **OAuth** and your browser will open for authorization.
    
    #### [Using Personal Access Token](#using-personal-access-token)
    
    1.  Go to [GitLab User Settings > Access Tokens](https://gitlab.com/-/user_settings/personal_access_tokens)
    2.  Click **Add new token**
    3.  Name: `OpenCode`, Scopes: `api`
    4.  Copy the token (starts with `glpat-`)
    5.  Enter it in the terminal
3.  Run the `/models` command to see available models.
    
    ```
    /models
    ```
    
    Three Claude-based models are available:
    
    -   **duo-chat-haiku-4-5** (Default) - Fast responses for quick tasks
    -   **duo-chat-sonnet-4-5** - Balanced performance for most workflows
    -   **duo-chat-opus-4-5** - Most capable for complex analysis

Note

You can also specify ‘GITLAB\_TOKEN’ environment variable if you don’t want to store token in opencode auth storage.

##### [Self-Hosted GitLab](#self-hosted-gitlab)

compliance note

OpenCode uses a small model for some AI tasks like generating the session title. It is configured to use gpt-5-nano by default, hosted by Zen. To lock OpenCode to only use your own GitLab-hosted instance, add the following to your `opencode.json` file. It is also recommended to disable session sharing.

```
{  "$schema": "https://opencode.ai/config.json",  "small_model": "gitlab/duo-chat-haiku-4-5",  "share": "disabled"}
```

For self-hosted GitLab instances:

Terminal window

```
export GITLAB_INSTANCE_URL=https://gitlab.company.comexport GITLAB_TOKEN=glpat-...
```

If your instance runs a custom AI Gateway:

Terminal window

```
GITLAB_AI_GATEWAY_URL=https://ai-gateway.company.com
```

Or add to your bash profile:

~/.bash\_profile

```
export GITLAB_INSTANCE_URL=https://gitlab.company.comexport GITLAB_AI_GATEWAY_URL=https://ai-gateway.company.comexport GITLAB_TOKEN=glpat-...
```

Note

Your GitLab administrator must:

1.  [Turn on GitLab Duo](https://docs.gitlab.com/user/duo_agent_platform/turn_on_off/#turn-gitlab-duo-on-or-off) for the user, group, or instance
2.  [Turn on the Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/turn_on_off/#turn-gitlab-duo-agent-platform-on-or-off) (GitLab 18.8+) or [enable beta and experimental features](https://docs.gitlab.com/user/duo_agent_platform/turn_on_off/#turn-on-beta-and-experimental-features) (GitLab 18.7 and earlier)
3.  For Self-Managed, [configure your instance](https://docs.gitlab.com/administration/gitlab_duo/configure/gitlab_self_managed/)

##### [OAuth for Self-Hosted instances](#oauth-for-self-hosted-instances)

In order to make Oauth working for your self-hosted instance, you need to create a new application (Settings → Applications) with the callback URL `http://127.0.0.1:8080/callback` and following scopes:

-   api (Access the API on your behalf)
-   read\_user (Read your personal information)
-   read\_repository (Allows read-only access to the repository)

Then expose application ID as environment variable:

Terminal window

```
export GITLAB_OAUTH_CLIENT_ID=your_application_id_here
```

More documentation on [opencode-gitlab-auth](https://www.npmjs.com/package/opencode-gitlab-auth) homepage.

##### [Configuration](#configuration)

Customize through `opencode.json`:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "gitlab": {      "options": {        "instanceUrl": "https://gitlab.com"      }    }  }}
```

##### [GitLab Duo Agent Platform (DAP) Workflow Models](#gitlab-duo-agent-platform-dap-workflow-models)

DAP workflow models provide an alternative execution path that routes tool calls through GitLab’s Duo Workflow Service (DWS) instead of the standard agentic chat. When a `duo-workflow-*` model is selected, OpenCode will:

1.  Discover available models from your GitLab namespace
2.  Present a selection picker if multiple models are available
3.  Cache the selected model to disk for fast subsequent startups
4.  Route tool execution requests through OpenCode’s permission-gated tool system

Available DAP workflow models follow the `duo-workflow-*` naming convention and are dynamically discovered from your GitLab instance.

##### [GitLab API Tools (Optional, but highly recommended)](#gitlab-api-tools-optional-but-highly-recommended)

To access GitLab tools (merge requests, issues, pipelines, CI/CD, etc.):

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "plugin": ["opencode-gitlab-plugin"]}
```

This plugin provides comprehensive GitLab repository management capabilities including MR reviews, issue tracking, pipeline monitoring, and more.

---

### [GitHub Copilot](#github-copilot)

To use your GitHub Copilot subscription with opencode:

Note

Some models might need a [Pro+ subscription](https://github.com/features/copilot/plans) to use.

1.  Run the `/connect` command and search for GitHub Copilot.
    
    ```
    /connect
    ```
    
2.  Navigate to [github.com/login/device](https://github.com/login/device) and enter the code.
    
    ```
    ┌ Login with GitHub Copilot││ https://github.com/login/device││ Enter code: 8F43-6FCF│└ Waiting for authorization...
    ```
    
3.  Now run the `/models` command to select the model you want.
    
    ```
    /models
    ```
    

---

### [GMI Cloud](#gmi-cloud)

To use GMI Cloud with OpenCode:

1.  Head over to the [GMI Cloud console](https://console.gmicloud.ai/) to create an API key. You can also review the [API reference](https://docs.gmicloud.ai/inference-engine/api-reference/llm-api-reference) for the endpoint details.
    
2.  Run the `/connect` command and search for **GMI Cloud**.
    
    ```
    /connect
    ```
    
3.  Enter your GMI Cloud API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select the model you want.
    
    ```
    /models
    ```
    

---

### [Google Vertex AI](#google-vertex-ai)

To use Google Vertex AI with OpenCode:

1.  Head over to the **Model Garden** in the Google Cloud Console and check the models available in your region.
    
    Note
    
    You need to have a Google Cloud project with Vertex AI API enabled.
    
2.  Set the required environment variables:
    
    -   `GOOGLE_CLOUD_PROJECT`: Your Google Cloud project ID
    -   `VERTEX_LOCATION` (optional): The region for Vertex AI (defaults to `global`)
    -   Authentication (choose one):
        -   `GOOGLE_APPLICATION_CREDENTIALS`: Path to your service account JSON key file
        -   Authenticate using gcloud CLI: `gcloud auth application-default login`
    
    Set them while running opencode.
    
    Terminal window
    
    ```
    GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json GOOGLE_CLOUD_PROJECT=your-project-id opencode
    ```
    
    Or add them to your bash profile.
    
    ~/.bash\_profile
    
    ```
    export GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.jsonexport GOOGLE_CLOUD_PROJECT=your-project-idexport VERTEX_LOCATION=global
    ```
    

Tip

The `global` region improves availability and reduces errors at no extra cost. Use regional endpoints (e.g., `us-central1`) for data residency requirements. [Learn more](https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-partner-models#regional_and_global_endpoints)

3.  Run the `/models` command to select the model you want.
    
    ```
    /models
    ```
    

---

### [Groq](#groq)

1.  Head over to the [Groq console](https://console.groq.com/), click **Create API Key**, and copy the key.
    
2.  Run the `/connect` command and search for Groq.
    
    ```
    /connect
    ```
    
3.  Enter the API key for the provider.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select the one you want.
    
    ```
    /models
    ```
    

---

### [Hugging Face](#hugging-face)

[Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers) provides access to open models supported by 17+ providers.

1.  Head over to [Hugging Face settings](https://huggingface.co/settings/tokens/new?ownUserPermissions=inference.serverless.write&tokenType=fineGrained) to create a token with permission to make calls to Inference Providers.
    
2.  Run the `/connect` command and search for **Hugging Face**.
    
    ```
    /connect
    ```
    
3.  Enter your Hugging Face token.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Kimi-K2-Instruct* or *GLM-4.6*.
    
    ```
    /models
    ```
    

---

### [Helicone](#helicone)

[Helicone](https://helicone.ai) is an LLM observability platform that provides logging, monitoring, and analytics for your AI applications. The Helicone AI Gateway routes your requests to the appropriate provider automatically based on the model.

1.  Head over to [Helicone](https://helicone.ai), create an account, and generate an API key from your dashboard.
    
2.  Run the `/connect` command and search for **Helicone**.
    
    ```
    /connect
    ```
    
3.  Enter your Helicone API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

For more providers and advanced features like caching and rate limiting, check the [Helicone documentation](https://docs.helicone.ai).

#### [Optional Configs](#optional-configs)

In the event you see a feature or model from Helicone that isn’t configured automatically through opencode, you can always configure it yourself.

Here’s [Helicone’s Model Directory](https://helicone.ai/models), you’ll need this to grab the IDs of the models you want to add.

~/.config/opencode/opencode.jsonc

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "helicone": {      "npm": "@ai-sdk/openai-compatible",      "name": "Helicone",      "options": {        "baseURL": "https://ai-gateway.helicone.ai",      },      "models": {        "gpt-4o": {          // Model ID (from Helicone's model directory page)          "name": "GPT-4o", // Your own custom name for the model        },        "claude-sonnet-4-20250514": {          "name": "Claude Sonnet 4",        },      },    },  },}
```

#### [Custom Headers](#custom-headers)

Helicone supports custom headers for features like caching, user tracking, and session management. Add them to your provider config using `options.headers`:

~/.config/opencode/opencode.jsonc

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "helicone": {      "npm": "@ai-sdk/openai-compatible",      "name": "Helicone",      "options": {        "baseURL": "https://ai-gateway.helicone.ai",        "headers": {          "Helicone-Cache-Enabled": "true",          "Helicone-User-Id": "opencode",        },      },    },  },}
```

##### [Session tracking](#session-tracking)

Helicone’s [Sessions](https://docs.helicone.ai/features/sessions) feature lets you group related LLM requests together. Use the [opencode-helicone-session](https://github.com/H2Shami/opencode-helicone-session) plugin to automatically log each OpenCode conversation as a session in Helicone.

Terminal window

```
npm install -g opencode-helicone-session
```

Add it to your config.

opencode.json

```
{  "plugin": ["opencode-helicone-session"]}
```

The plugin injects `Helicone-Session-Id` and `Helicone-Session-Name` headers into your requests. In Helicone’s Sessions page, you’ll see each OpenCode conversation listed as a separate session.

##### [Common Helicone headers](#common-helicone-headers)

Header

Description

`Helicone-Cache-Enabled`

Enable response caching (`true`/`false`)

`Helicone-User-Id`

Track metrics by user

`Helicone-Property-[Name]`

Add custom properties (e.g., `Helicone-Property-Environment`)

`Helicone-Prompt-Id`

Associate requests with prompt versions

See the [Helicone Header Directory](https://docs.helicone.ai/helicone-headers/header-directory) for all available headers.

---

### [llama.cpp](#llamacpp)

You can configure opencode to use local models through [llama.cpp’s](https://github.com/ggml-org/llama.cpp) llama-server utility

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "llama.cpp": {      "npm": "@ai-sdk/openai-compatible",      "name": "llama-server (local)",      "options": {        "baseURL": "http://127.0.0.1:8080/v1"      },      "models": {        "qwen3-coder:a3b": {          "name": "Qwen3-Coder: a3b-30b (local)",          "limit": {            "context": 128000,            "output": 65536          }        }      }    }  }}
```

In this example:

-   `llama.cpp` is the custom provider ID. This can be any string you want.
-   `npm` specifies the package to use for this provider. Here, `@ai-sdk/openai-compatible` is used for any OpenAI-compatible API.
-   `name` is the display name for the provider in the UI.
-   `options.baseURL` is the endpoint for the local server.
-   `models` is a map of model IDs to their configurations. The model name will be displayed in the model selection list.

---

### [IO.NET](#ionet)

IO.NET offers 17 models optimized for various use cases:

1.  Head over to the [IO.NET console](https://ai.io.net/), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **IO.NET**.
    
    ```
    /connect
    ```
    
3.  Enter your IO.NET API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model.
    
    ```
    /models
    ```
    

---

### [LM Studio](#lm-studio)

You can configure opencode to use local models through LM Studio.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "lmstudio": {      "npm": "@ai-sdk/openai-compatible",      "name": "LM Studio (local)",      "options": {        "baseURL": "http://127.0.0.1:1234/v1"      },      "models": {        "google/gemma-3n-e4b": {          "name": "Gemma 3n-e4b (local)"        }      }    }  }}
```

In this example:

-   `lmstudio` is the custom provider ID. This can be any string you want.
-   `npm` specifies the package to use for this provider. Here, `@ai-sdk/openai-compatible` is used for any OpenAI-compatible API.
-   `name` is the display name for the provider in the UI.
-   `options.baseURL` is the endpoint for the local server.
-   `models` is a map of model IDs to their configurations. The model name will be displayed in the model selection list.

---

### [Moonshot AI](#moonshot-ai)

To use Kimi K2 from Moonshot AI:

1.  Head over to the [Moonshot AI console](https://platform.moonshot.ai/console), create an account, and click **Create API key**.
    
2.  Run the `/connect` command and search for **Moonshot AI**.
    
    ```
    /connect
    ```
    
3.  Enter your Moonshot API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select *Kimi K2*.
    
    ```
    /models
    ```
    

---

### [MiniMax](#minimax)

1.  Head over to the [MiniMax API Console](https://platform.minimax.io/login), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **MiniMax**.
    
    ```
    /connect
    ```
    
3.  Enter your MiniMax API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *M2.1*.
    
    ```
    /models
    ```
    

---

### [NVIDIA](#nvidia)

NVIDIA provides access to Nemotron models and many other open models through [build.nvidia.com](https://build.nvidia.com) for free.

1.  Head over to [build.nvidia.com](https://build.nvidia.com), create an account, and generate an API key.
    
2.  Run the `/connect` command and search for **NVIDIA**.
    
    ```
    /connect
    ```
    
3.  Enter your NVIDIA API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like nemotron-3-super-120b-a12b.
    
    ```
    /models
    ```
    

#### [On-Prem / NIM](#on-prem--nim)

You can also use NVIDIA models locally via [NVIDIA NIM](https://docs.nvidia.com/nim/) by setting a custom base URL.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "nvidia": {      "options": {        "baseURL": "http://localhost:8000/v1"      }    }  }}
```

#### [Environment Variable](#environment-variable-1)

Alternatively, set your API key as an environment variable.

```
export NVIDIA_API_KEY=nvapi-your-key-here
```

---

### [Nebius Token Factory](#nebius-token-factory)

1.  Head over to the [Nebius Token Factory console](https://tokenfactory.nebius.com/), create an account, and click **Add Key**.
    
2.  Run the `/connect` command and search for **Nebius Token Factory**.
    
    ```
    /connect
    ```
    
3.  Enter your Nebius Token Factory API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Kimi K2 Instruct*.
    
    ```
    /models
    ```
    

---

### [Ollama](#ollama)

You can configure opencode to use local models through Ollama.

Tip

Ollama can automatically configure itself for OpenCode. See the [Ollama integration docs](https://docs.ollama.com/integrations/opencode) for details.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "ollama": {      "npm": "@ai-sdk/openai-compatible",      "name": "Ollama (local)",      "options": {        "baseURL": "http://localhost:11434/v1"      },      "models": {        "llama2": {          "name": "Llama 2"        }      }    }  }}
```

In this example:

-   `ollama` is the custom provider ID. This can be any string you want.
-   `npm` specifies the package to use for this provider. Here, `@ai-sdk/openai-compatible` is used for any OpenAI-compatible API.
-   `name` is the display name for the provider in the UI.
-   `options.baseURL` is the endpoint for the local server.
-   `models` is a map of model IDs to their configurations. The model name will be displayed in the model selection list.

Tip

If tool calls aren’t working, try increasing `num_ctx` in Ollama. Start around 16k - 32k.

---

### [Ollama Cloud](#ollama-cloud)

To use Ollama Cloud with OpenCode:

1.  Head over to [https://ollama.com/](https://ollama.com/) and sign in or create an account.
    
2.  Navigate to **Settings** > **Keys** and click **Add API Key** to generate a new API key.
    
3.  Copy the API key for use in OpenCode.
    
4.  Run the `/connect` command and search for **Ollama Cloud**.
    
    ```
    /connect
    ```
    
5.  Enter your Ollama Cloud API key.
    
    ```
    ┌ API key││└ enter
    ```
    
6.  **Important**: Before using cloud models in OpenCode, you must pull the model information locally:
    
    Terminal window
    
    ```
    ollama pull gpt-oss:20b-cloud
    ```
    
7.  Run the `/models` command to select your Ollama Cloud model.
    
    ```
    /models
    ```
    

---

### [OpenAI](#openai)

We recommend signing up for [ChatGPT Plus or Pro](https://chatgpt.com/pricing).

1.  Once you’ve signed up, run the `/connect` command and select OpenAI.
    
    ```
    /connect
    ```
    
2.  Here you can select the **ChatGPT Plus/Pro** option and it’ll open your browser and ask you to authenticate.
    
    ```
    ┌ Select auth method││ ChatGPT Plus/Pro│ Manually enter API Key└
    ```
    
3.  Now all the OpenAI models should be available when you use the `/models` command.
    
    ```
    /models
    ```
    

##### [Using API keys](#using-api-keys)

If you already have an API key, you can select **Manually enter API Key** and paste it in your terminal.

---

### [OpenCode Zen](#opencode-zen-1)

OpenCode Zen is a list of tested and verified models provided by the OpenCode team. [Learn more](/docs/zen).

1.  Sign in to **[OpenCode Zen](https://opencode.ai/auth)** and click **Create API Key**.
    
2.  Run the `/connect` command and search for **OpenCode Zen**.
    
    ```
    /connect
    ```
    
3.  Enter your OpenCode API key.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Run the `/models` command to select a model like *Qwen 3 Coder 480B*.
    
    ```
    /models
    ```
    

---

### [OpenRouter](#openrouter)

1.  Head over to the [OpenRouter dashboard](https://openrouter.ai/settings/keys), click **Create API Key**, and copy the key.
    
2.  Run the `/connect` command and search for OpenRouter.
    
    ```
    /connect
    ```
    
3.  Enter the API key for the provider.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Many OpenRouter models are preloaded by default, run the `/models` command to select the one you want.
    
    ```
    /models
    ```
    
    You can also add additional models through your opencode config.
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "openrouter": {      "models": {        "somecoolnewmodel": {}      }    }  }}
    ```
    
5.  You can also customize them through your opencode config. Here’s an example of specifying a provider
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "openrouter": {      "models": {        "moonshotai/kimi-k2": {          "options": {            "provider": {              "order": ["baseten"],              "allow_fallbacks": false            }          }        }      }    }  }}
    ```
    

---

### [LLM Gateway](#llm-gateway)

1.  Head over to the [LLM Gateway dashboard](https://llmgateway.io/dashboard), click **Create API Key**, and copy the key.
    
2.  Run the `/connect` command and search for LLM Gateway.
    
    ```
    /connect
    ```
    
3.  Enter the API key for the provider.
    
    ```
    ┌ API key││└ enter
    ```
    
4.  Many LLM Gateway models are preloaded by default, run the `/models` command to select the one you want.
    
    ```
    /models
    ```
    
    You can also add additional models through your opencode config.
    
    opencode.json
    
    ```
    {  "$schema": "https://opencode.ai/config.json",  "provider": {    "llmgateway": {      "models": {        "somecoolnewmodel": {}      }    }  }}
    ```
    
5.  You can also customize them through your opencode config. Here’s an example of specifying a provider
    
    opencode.json
    
    ```

...18570 bytes truncated...

The tool call succeeded but the output was truncated. Full output saved to: C:\Users\HUAWEI\.local\share\opencode\tool-output\tool_f6d4ffeda001Uuan1x1ngiQw9g
Use the Task tool to have explore agent process this file with Grep and Read (with offset/limit). Do NOT read the full file yourself - delegate to save context.
```

**Tool: webfetch**

**Input:**
```json
{
  "format": "markdown",
  "url": "https://opencode.ai/docs/config/"
}
```

**Output:**
```
Config | OpenCode     [Skip to content](#_top)

  [![](/docs/_astro/logo-dark.DOStV66V.svg) ![](/docs/_astro/logo-light.B0yzR0O5.svg) OpenCode](/docs/)

[app.header.home](/)[app.header.docs](/docs/)

[](https://github.com/anomalyco/opencode)[](https://opencode.ai/discord)

Search CtrlK

Cancel

-   [Intro](/docs/)
-   [Config](/docs/config/)
-   [Providers](/docs/providers/)
-   [Network](/docs/network/)
-   [Enterprise](/docs/enterprise/)
-   [Troubleshooting](/docs/troubleshooting/)
-   [Windows](/docs/windows-wsl)
-   Usage
    
    -   [Go](/docs/go/)
    -   [TUI](/docs/tui/)
    -   [CLI](/docs/cli/)
    -   [Web](/docs/web/)
    -   [IDE](/docs/ide/)
    -   [Zen](/docs/zen/)
    -   [Share](/docs/share/)
    -   [GitHub](/docs/github/)
    -   [GitLab](/docs/gitlab/)
    
-   Configure
    
    -   [Tools](/docs/tools/)
    -   [Rules](/docs/rules/)
    -   [Agents](/docs/agents/)
    -   [Models](/docs/models/)
    -   [Themes](/docs/themes/)
    -   [Keybinds](/docs/keybinds/)
    -   [Commands](/docs/commands/)
    -   [Formatters](/docs/formatters/)
    -   [Permissions](/docs/permissions/)
    -   [Policies](/docs/policies/)
    -   [LSP Servers](/docs/lsp/)
    -   [MCP servers](/docs/mcp-servers/)
    -   [ACP Support](/docs/acp/)
    -   [Agent Skills](/docs/skills/)
    -   [References](/docs/references/)
    -   [Custom Tools](/docs/custom-tools/)
    
-   Develop
    
    -   [SDK](/docs/sdk/)
    -   [Server](/docs/server/)
    -   [Plugins](/docs/plugins/)
    -   [Ecosystem](/docs/ecosystem/)
    

[GitHub](https://github.com/anomalyco/opencode)[Discord](https://opencode.ai/discord)

Select theme DarkLightAuto   Select language EnglishالعربيةBosanskiDanskDeutschEspañolFrançaisItaliano日本語한국어Norsk BokmålPolskiPortuguês (Brasil)РусскийไทยTürkçe简体中文繁體中文

On this page

-   [Overview](#_top)
-   [Format](#format)
-   [Locations](#locations)
    -   [Precedence order](#precedence-order)
    -   [Remote](#remote)
    -   [Global](#global)
    -   [Per project](#per-project)
    -   [Custom path](#custom-path)
    -   [Custom directory](#custom-directory)
    -   [Managed settings](#managed-settings)
-   [Schema](#schema)
    -   [TUI](#tui)
    -   [Server](#server)
    -   [Shell](#shell)
    -   [Tools](#tools)
    -   [Models](#models)
    -   [Policies](#policies)
    -   [Image attachments](#image-attachments)
    -   [Themes](#themes)
    -   [Agents](#agents)
    -   [Default agent](#default-agent)
    -   [Subagent depth](#subagent-depth)
    -   [Sharing](#sharing)
    -   [Commands](#commands)
    -   [Keybinds](#keybinds)
    -   [Snapshot](#snapshot)
    -   [Autoupdate](#autoupdate)
    -   [Formatters](#formatters)
    -   [LSP Servers](#lsp-servers)
    -   [Permissions](#permissions)
    -   [Compaction](#compaction)
    -   [Watcher](#watcher)
    -   [MCP servers](#mcp-servers)
    -   [Plugins](#plugins)
    -   [Instructions](#instructions)
    -   [Disabled providers](#disabled-providers)
    -   [Enabled providers](#enabled-providers)
    -   [Experimental](#experimental)
-   [Variables](#variables)
    -   [Env vars](#env-vars)
    -   [Files](#files)

## On this page

-   [Overview](#_top)
-   [Format](#format)
-   [Locations](#locations)
    -   [Precedence order](#precedence-order)
    -   [Remote](#remote)
    -   [Global](#global)
    -   [Per project](#per-project)
    -   [Custom path](#custom-path)
    -   [Custom directory](#custom-directory)
    -   [Managed settings](#managed-settings)
-   [Schema](#schema)
    -   [TUI](#tui)
    -   [Server](#server)
    -   [Shell](#shell)
    -   [Tools](#tools)
    -   [Models](#models)
    -   [Policies](#policies)
    -   [Image attachments](#image-attachments)
    -   [Themes](#themes)
    -   [Agents](#agents)
    -   [Default agent](#default-agent)
    -   [Subagent depth](#subagent-depth)
    -   [Sharing](#sharing)
    -   [Commands](#commands)
    -   [Keybinds](#keybinds)
    -   [Snapshot](#snapshot)
    -   [Autoupdate](#autoupdate)
    -   [Formatters](#formatters)
    -   [LSP Servers](#lsp-servers)
    -   [Permissions](#permissions)
    -   [Compaction](#compaction)
    -   [Watcher](#watcher)
    -   [MCP servers](#mcp-servers)
    -   [Plugins](#plugins)
    -   [Instructions](#instructions)
    -   [Disabled providers](#disabled-providers)
    -   [Enabled providers](#enabled-providers)
    -   [Experimental](#experimental)
-   [Variables](#variables)
    -   [Env vars](#env-vars)
    -   [Files](#files)

# Config

Using the OpenCode JSON config.

You can configure OpenCode using a JSON config file.

---

## [Format](#format)

OpenCode supports both **JSON** and **JSONC** (JSON with Comments) formats.

opencode.jsonc

```
{  "$schema": "https://opencode.ai/config.json",  "model": "anthropic/claude-sonnet-4-5",  "autoupdate": true,  "server": {    "port": 4096,  },}
```

---

## [Locations](#locations)

You can place your config in a couple of different locations and they have a different order of precedence.

Note

Configuration files are **merged together**, not replaced.

Configuration files are merged together, not replaced. Settings from the following config locations are combined. Later configs override earlier ones only for conflicting keys. Non-conflicting settings from all configs are preserved.

For example, if your global config sets `autoupdate: true` and your project config sets `model: "anthropic/claude-sonnet-4-5"`, the final configuration will include both settings.

---

### [Precedence order](#precedence-order)

Config sources are loaded in this order (later sources override earlier ones):

1.  **Remote config** (from `.well-known/opencode`) - organizational defaults
2.  **Global config** (`~/.config/opencode/opencode.json`) - user preferences
3.  **Custom config** (`OPENCODE_CONFIG` env var) - custom overrides
4.  **Project config** (`opencode.json` in project) - project-specific settings
5.  **`.opencode` directories** - agents, commands, plugins
6.  **Inline config** (`OPENCODE_CONFIG_CONTENT` env var) - runtime overrides
7.  **Managed config files** (`/Library/Application Support/opencode/` on macOS) - admin-controlled
8.  **macOS managed preferences** (`.mobileconfig` via MDM) - highest priority, not user-overridable

This means project configs can override global defaults, and global configs can override remote organizational defaults. Managed settings override everything.

Note

The `.opencode` and `~/.config/opencode` directories use **plural names** for subdirectories: `agents/`, `commands/`, `modes/`, `plugins/`, `skills/`, `tools/`, and `themes/`. Singular names (e.g., `agent/`) are also supported for backwards compatibility.

---

### [Remote](#remote)

Organizations can provide default configuration via the `.well-known/opencode` endpoint. This is fetched automatically when you authenticate with a provider that supports it.

Remote config is loaded first, serving as the base layer. All other config sources (global, project) can override these defaults.

For example, if your organization provides MCP servers that are disabled by default:

Remote config from .well-known/opencode

```
{  "mcp": {    "jira": {      "type": "remote",      "url": "https://jira.example.com/mcp",      "enabled": false    }  }}
```

You can enable specific servers in your local config:

opencode.json

```
{  "mcp": {    "jira": {      "type": "remote",      "url": "https://jira.example.com/mcp",      "enabled": true    }  }}
```

---

### [Global](#global)

Place your global OpenCode config in `~/.config/opencode/opencode.json`. Use global config for user-wide server/runtime preferences like providers, models, and permissions.

For TUI-specific settings, use `~/.config/opencode/tui.json`.

Global config overrides remote organizational defaults.

---

### [Per project](#per-project)

Add `opencode.json` in your project root. Project config has the highest precedence among standard config files - it overrides both global and remote configs.

For project-specific TUI settings, add `tui.json` alongside it.

Tip

Place project specific config in the root of your project.

When OpenCode starts up, it first looks for a config file in the current directory, then traverses up to the nearest Git directory.

This is also safe to be checked into Git and uses the same schema as the global one.

---

### [Custom path](#custom-path)

Specify a custom config file path using the `OPENCODE_CONFIG` environment variable.

Terminal window

```
export OPENCODE_CONFIG=/path/to/my/custom-config.jsonopencode run "Hello world"
```

Custom config is loaded between global and project configs in the precedence order.

---

### [Custom directory](#custom-directory)

Specify a custom config directory using the `OPENCODE_CONFIG_DIR` environment variable. This directory will be searched for agents, commands, modes, and plugins just like the standard `.opencode` directory, and should follow the same structure.

Terminal window

```
export OPENCODE_CONFIG_DIR=/path/to/my/config-directoryopencode run "Hello world"
```

The custom directory is loaded after the global config and `.opencode` directories, so it **can override** their settings.

---

### [Managed settings](#managed-settings)

Organizations can enforce configuration that users cannot override. Managed settings are loaded at the highest priority tier.

#### [File-based](#file-based)

Drop an `opencode.json` or `opencode.jsonc` file in the system managed config directory:

Platform

Path

macOS

`/Library/Application Support/opencode/`

Linux

`/etc/opencode/`

Windows

`%ProgramData%\opencode`

These directories require admin/root access to write, so users cannot modify them.

#### [macOS managed preferences](#macos-managed-preferences)

On macOS, OpenCode reads managed preferences from the `ai.opencode.managed` preference domain. Deploy a `.mobileconfig` via MDM (Jamf, Kandji, FleetDM) and the settings are enforced automatically.

OpenCode checks these paths:

1.  `/Library/Managed Preferences/<user>/ai.opencode.managed.plist`
2.  `/Library/Managed Preferences/ai.opencode.managed.plist`

The plist keys map directly to `opencode.json` fields. MDM metadata keys (`PayloadUUID`, `PayloadType`, etc.) are stripped automatically.

**Creating a `.mobileconfig`**

Use the `ai.opencode.managed` PayloadType. The OpenCode config keys go directly in the payload dict:

```
<?xml version="1.0" encoding="UTF-8"?><!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"  "http://www.apple.com/DTDs/PropertyList-1.0.dtd"><plist version="1.0"><dict>  <key>PayloadContent</key>  <array>    <dict>      <key>PayloadType</key>      <string>ai.opencode.managed</string>      <key>PayloadIdentifier</key>      <string>com.example.opencode.config</string>      <key>PayloadUUID</key>      <string>GENERATE-YOUR-OWN-UUID</string>      <key>PayloadVersion</key>      <integer>1</integer>      <key>share</key>      <string>disabled</string>      <key>server</key>      <dict>        <key>hostname</key>        <string>127.0.0.1</string>      </dict>      <key>permission</key>      <dict>        <key>*</key>        <string>ask</string>        <key>bash</key>        <dict>          <key>*</key>          <string>ask</string>          <key>rm -rf *</key>          <string>deny</string>        </dict>      </dict>    </dict>  </array>  <key>PayloadType</key>  <string>Configuration</string>  <key>PayloadIdentifier</key>  <string>com.example.opencode</string>  <key>PayloadUUID</key>  <string>GENERATE-YOUR-OWN-UUID</string>  <key>PayloadVersion</key>  <integer>1</integer></dict></plist>
```

Generate unique UUIDs with `uuidgen`. Customize the settings to match your organization’s requirements.

**Deploying via MDM**

-   **Jamf Pro:** Computers > Configuration Profiles > Upload > scope to target devices or smart groups
-   **FleetDM:** Add the `.mobileconfig` to your gitops repo under `mdm.macos_settings.custom_settings` and run `fleetctl apply`

**Verifying on a device**

Double-click the `.mobileconfig` to install locally for testing (shows in System Settings > Privacy & Security > Profiles), then run:

Terminal window

```
opencode debug config
```

All managed preference keys appear in the resolved config and cannot be overridden by user or project configuration.

---

## [Schema](#schema)

The server/runtime config schema is defined in [**`opencode.ai/config.json`**](https://opencode.ai/config.json).

TUI config uses [**`opencode.ai/tui.json`**](https://opencode.ai/tui.json).

Your editor should be able to validate and autocomplete based on the schema.

---

### [TUI](#tui)

Use a dedicated `tui.json` (or `tui.jsonc`) file for TUI-specific settings.

tui.json

```
{  "$schema": "https://opencode.ai/tui.json",  "scroll_speed": 3,  "scroll_acceleration": {    "enabled": true  },  "diff_style": "auto",  "mouse": true,  "attention": {    "enabled": true,    "notifications": true,    "sound": true,    "volume": 0.4  }}
```

Use `OPENCODE_TUI_CONFIG` to point to a custom TUI config file.

Set `attention.enabled` to turn on TUI desktop notifications and sounds. See [TUI attention](/docs/tui#attention).

Legacy `theme`, `keybinds`, and `tui` keys in `opencode.json` are deprecated and automatically migrated when possible.

---

### [Server](#server)

You can configure server settings for the `opencode serve` and `opencode web` commands through the `server` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "server": {    "port": 4096,    "hostname": "0.0.0.0",    "mdns": true,    "mdnsDomain": "myproject.local",    "cors": ["http://localhost:5173"]  }}
```

Available options:

-   `port` - Port to listen on.
-   `hostname` - Hostname to listen on. When `mdns` is enabled and no hostname is set, defaults to `0.0.0.0`.
-   `mdns` - Enable mDNS service discovery. This allows other devices on the network to discover your OpenCode server.
-   `mdnsDomain` - Custom domain name for mDNS service. Defaults to `opencode.local`. Useful for running multiple instances on the same network.
-   `cors` - Additional origins to allow for CORS when using the HTTP server from a browser-based client. Values must be full origins (scheme + host + optional port), eg `https://app.example.com`.

[Learn more about the server here](/docs/server).

---

### [Shell](#shell)

You can configure the shell used for the interactive terminal using the `shell` option. Compatible shells are also used for agent tool calls.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "shell": "pwsh"}
```

If not specified, OpenCode will automatically discover and use a sensible default based on your operating system (e.g. `pwsh` or `cmd.exe` on Windows, `/bin/zsh` or `/bin/bash` on macOS/Linux). You can provide an absolute path or a short name.

---

### [Tools](#tools)

You can manage the tools an LLM can use through the `tools` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "tools": {    "write": false,    "bash": false  }}
```

[Learn more about tools here](/docs/tools).

---

### [Models](#models)

You can configure the providers and models you want to use in your OpenCode config through the `provider`, `model` and `small_model` options.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {},  "model": "anthropic/claude-sonnet-4-5",  "small_model": "anthropic/claude-haiku-4-5"}
```

The `small_model` option configures a separate model for lightweight tasks like title generation. By default, OpenCode tries to use a cheaper model if one is available from your provider, otherwise it falls back to your main model.

Provider options can include `timeout`, `chunkTimeout`, and `setCacheKey`:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "anthropic": {      "options": {        "timeout": 600000,        "chunkTimeout": 30000,        "setCacheKey": true      }    }  }}
```

-   `timeout` - Request timeout in milliseconds (default: 300000). Set to `false` to disable.
-   `chunkTimeout` - Timeout in milliseconds between streamed response chunks. If no chunk arrives in time, the request is aborted.
-   `setCacheKey` - Ensure a cache key is always set for designated provider.

You can also configure [local models](/docs/models#local). [Learn more](/docs/models).

---

### [Policies](#policies)

Use the `experimental.policies` option to allow or deny OpenCode actions on configured resources. Currently, policies can control which providers OpenCode may use.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "experimental": {    "policies": [      {        "effect": "deny",        "action": "provider.use",        "resource": "openai"      }    ]  }}
```

[Learn more about policies here](/docs/policies).

---

### [Image attachments](#image-attachments)

OpenCode normalizes image attachments before sending them to the model. By default, images are resized when they exceed `2000x2000` pixels or `5242880` base64 bytes.

Configure image attachment limits with the `attachment.image` option:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "attachment": {    "image": {      "auto_resize": true,      "max_width": 2000,      "max_height": 2000,      "max_base64_bytes": 5242880    }  }}
```

-   `auto_resize` - Resize images that exceed the configured limits before provider requests. Set to `false` to reject oversized images instead.
-   `max_width` - Maximum image width in pixels before resizing or rejection.
-   `max_height` - Maximum image height in pixels before resizing or rejection.
-   `max_base64_bytes` - Maximum encoded image payload size. This is the base64 payload size, not the original file size.

If an image still cannot fit after resizing, OpenCode omits oversized tool-result images or fails oversized user-provided images with an image size error.

---

#### [Provider-Specific Options](#provider-specific-options)

Some providers support additional configuration options beyond the generic `timeout` and `apiKey` settings.

##### [Amazon Bedrock](#amazon-bedrock)

Amazon Bedrock supports AWS-specific configuration:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "provider": {    "amazon-bedrock": {      "options": {        "region": "us-east-1",        "profile": "my-aws-profile",        "endpoint": "https://bedrock-runtime.us-east-1.vpce-xxxxx.amazonaws.com"      }    }  }}
```

-   `region` - AWS region for Bedrock (defaults to `AWS_REGION` env var or `us-east-1`)
-   `profile` - AWS named profile from `~/.aws/credentials` (defaults to `AWS_PROFILE` env var)
-   `endpoint` - Custom endpoint URL for VPC endpoints. This is an alias for the generic `baseURL` option using AWS-specific terminology. If both are specified, `endpoint` takes precedence.

Note

Bearer tokens (`AWS_BEARER_TOKEN_BEDROCK` or `/connect`) take precedence over profile-based authentication. See [authentication precedence](/docs/providers#authentication-precedence) for details.

[Learn more about Amazon Bedrock configuration](/docs/providers#amazon-bedrock).

---

### [Themes](#themes)

Set your UI theme in `tui.json`.

tui.json

```
{  "$schema": "https://opencode.ai/tui.json",  "theme": "tokyonight"}
```

[Learn more here](/docs/themes).

---

### [Agents](#agents)

You can configure specialized agents for specific tasks through the `agent` option.

opencode.jsonc

```
{  "$schema": "https://opencode.ai/config.json",  "agent": {    "code-reviewer": {      "description": "Reviews code for best practices and potential issues",      "model": "anthropic/claude-sonnet-4-5",      "prompt": "You are a code reviewer. Focus on security, performance, and maintainability.",      "tools": {        // Disable file modification tools for review-only agent        "write": false,        "edit": false,      },    },  },}
```

You can also define agents using markdown files in `~/.config/opencode/agents/` or `.opencode/agents/`. [Learn more here](/docs/agents).

---

### [Default agent](#default-agent)

You can set the default agent using the `default_agent` option. This determines which agent is used when none is explicitly specified.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "default_agent": "plan"}
```

The default agent must be a primary agent (not a subagent). This can be a built-in agent like `"build"` or `"plan"`, or a [custom agent](/docs/agents) you’ve defined. If the specified agent doesn’t exist or is a subagent, OpenCode will fall back to `"build"` with a warning.

This setting applies across all interfaces: TUI, CLI (`opencode run`), desktop app, and GitHub Action.

---

### [Subagent depth](#subagent-depth)

You can control how deeply subagents can invoke other subagents using the `subagent_depth` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "subagent_depth": 2}
```

The default is `1`, which allows primary agents to launch subagents but prevents those subagents from launching additional subagents. Set it to `2` to allow one additional level of nested subagents, or `0` to prevent all subagent launches.

---

### [Sharing](#sharing)

You can configure the [share](/docs/share) feature through the `share` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "share": "manual"}
```

This takes:

-   `"manual"` - Allow manual sharing via commands (default)
-   `"auto"` - Automatically share new conversations
-   `"disabled"` - Disable sharing entirely

By default, sharing is set to manual mode where you need to explicitly share conversations using the `/share` command.

---

### [Commands](#commands)

You can configure custom commands for repetitive tasks through the `command` option.

opencode.jsonc

```
{  "$schema": "https://opencode.ai/config.json",  "command": {    "test": {      "template": "Run the full test suite with coverage report and show any failures.\nFocus on the failing tests and suggest fixes.",      "description": "Run tests with coverage",      "agent": "build",      "model": "anthropic/claude-haiku-4-5",    },    "component": {      "template": "Create a new React component named $ARGUMENTS with TypeScript support.\nInclude proper typing and basic structure.",      "description": "Create a new component",    },  },}
```

You can also define commands using markdown files in `~/.config/opencode/commands/` or `.opencode/commands/`. [Learn more here](/docs/commands).

---

### [Keybinds](#keybinds)

Customize TUI keyboard shortcuts in `tui.json` with `keybinds`.

tui.json

```
{  "$schema": "https://opencode.ai/tui.json",  "keybinds": {    "command_list": "ctrl+p"  }}
```

`keybinds` is merged with built-in defaults, so you only need to configure the shortcuts you want to change.

[Learn more here](/docs/keybinds).

---

### [Snapshot](#snapshot)

OpenCode uses snapshots to track file changes during agent operations, enabling you to undo and revert changes within a session. Snapshots are enabled by default.

For large repositories or projects with many submodules, the snapshot system can cause slow indexing and significant disk usage as it tracks all changes using an internal git repository. You can disable snapshots using the `snapshot` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "snapshot": false}
```

Note that disabling snapshots means changes made by the agent cannot be rolled back through the UI.

---

### [Autoupdate](#autoupdate)

OpenCode will automatically download any new updates when it starts up. You can disable this with the `autoupdate` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "autoupdate": false}
```

If you don’t want updates but want to be notified when a new version is available, set `autoupdate` to `"notify"`. Notice that this only works if it was not installed using a package manager such as Homebrew.

---

### [Formatters](#formatters)

You can enable and configure code formatters through the `formatter` option. Omit it to keep formatters disabled.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "formatter": true}
```

Use an object to keep built-ins enabled while configuring overrides or custom formatters.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "formatter": {    "prettier": {      "disabled": true    },    "custom-prettier": {      "command": ["npx", "prettier", "--write", "$FILE"],      "environment": {        "NODE_ENV": "development"      },      "extensions": [".js", ".ts", ".jsx", ".tsx"]    }  }}
```

[Learn more about formatters here](/docs/formatters).

---

### [LSP Servers](#lsp-servers)

You can enable and configure LSP servers through the `lsp` option. Omit it to keep LSP disabled.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "lsp": true}
```

Use an object to keep built-ins enabled while configuring overrides or custom LSP servers.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "lsp": {    "typescript": {      "disabled": true    }  }}
```

[Learn more about LSP servers here](/docs/lsp).

---

### [Permissions](#permissions)

By default, opencode **allows all operations** without requiring explicit approval. You can change this using the `permission` option.

For example, to ensure that the `edit` and `bash` tools require user approval:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "permission": {    "edit": "ask",    "bash": "ask"  }}
```

[Learn more about permissions here](/docs/permissions).

---

### [Compaction](#compaction)

You can control context compaction behavior through the `compaction` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "compaction": {    "auto": true,    "prune": false,    "reserved": 10000  }}
```

-   `auto` - Automatically compact the session when context is full (default: `true`).
-   `prune` - Remove old tool outputs to save tokens (default: `false`). Set to `true` to enable pruning.
-   `reserved` - Token buffer for compaction. Leaves enough window to avoid overflow during compaction.

---

### [Watcher](#watcher)

You can configure file watcher ignore patterns through the `watcher` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "watcher": {    "ignore": ["node_modules/**", "dist/**", ".git/**"]  }}
```

Patterns follow glob syntax. Use this to exclude noisy directories from file watching.

---

### [MCP servers](#mcp-servers)

You can configure MCP servers you want to use through the `mcp` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "mcp": {}}
```

[Learn more here](/docs/mcp-servers).

---

### [Plugins](#plugins)

[Plugins](/docs/plugins) extend OpenCode with custom tools, hooks, and integrations.

Place plugin files in `.opencode/plugins/` or `~/.config/opencode/plugins/`. You can also load plugins from npm through the `plugin` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "plugin": ["opencode-helicone-session", "@my-org/custom-plugin"]}
```

[Learn more here](/docs/plugins).

---

### [Instructions](#instructions)

You can configure the instructions for the model you’re using through the `instructions` option.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "instructions": ["CONTRIBUTING.md", "docs/guidelines.md", ".cursor/rules/*.md"]}
```

This takes an array of paths and glob patterns to instruction files. [Learn more about rules here](/docs/rules).

---

### [Disabled providers](#disabled-providers)

You can disable providers that are loaded automatically through the `disabled_providers` option. This is useful when you want to prevent certain providers from being loaded even if their credentials are available.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "disabled_providers": ["openai", "gemini"]}
```

Note

The `disabled_providers` takes priority over `enabled_providers`.

The `disabled_providers` option accepts an array of provider IDs. When a provider is disabled:

-   It won’t be loaded even if environment variables are set.
-   It won’t be loaded even if API keys are configured through the `/connect` command.
-   The provider’s models won’t appear in the model selection list.

---

### [Enabled providers](#enabled-providers)

You can specify an allowlist of providers through the `enabled_providers` option. When set, only the specified providers will be enabled and all others will be ignored.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "enabled_providers": ["anthropic", "openai"]}
```

This is useful when you want to restrict OpenCode to only use specific providers rather than disabling them one by one.

Note

The `disabled_providers` takes priority over `enabled_providers`.

If a provider appears in both `enabled_providers` and `disabled_providers`, the `disabled_providers` takes priority for backwards compatibility.

---

### [Experimental](#experimental)

The `experimental` key contains options that are under active development.

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "experimental": {}}
```

Caution

Experimental options are not stable. They may change or be removed without notice.

---

## [Variables](#variables)

You can use variable substitution in your config files to reference environment variables and file contents.

---

### [Env vars](#env-vars)

Use `{env:VARIABLE_NAME}` to substitute environment variables:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "model": "{env:OPENCODE_MODEL}",  "provider": {    "anthropic": {      "models": {},      "options": {        "apiKey": "{env:ANTHROPIC_API_KEY}"      }    }  }}
```

If the environment variable is not set, it will be replaced with an empty string.

---

### [Files](#files)

Use `{file:path/to/file}` to substitute the contents of a file:

opencode.json

```
{  "$schema": "https://opencode.ai/config.json",  "instructions": ["./custom-instructions.md"],  "provider": {    "openai": {      "options": {        "apiKey": "{file:~/.secrets/openai-key}"      }    }  }}
```

File paths can be:

-   Relative to the config file directory
-   Or absolute paths starting with `/` or `~`

These are useful for:

-   Keeping sensitive data like API keys in separate files.
-   Including large instruction files without cluttering your config.
-   Sharing common configuration snippets across multiple config files.

[Edit page](https://github.com/anomalyco/opencode/edit/dev/packages/web/src/content/docs/config.mdx)[Found a bug? Open an issue](https://github.com/anomalyco/opencode/issues/new)[Join our Discord community](https://opencode.ai/discord) Select language EnglishالعربيةBosanskiDanskDeutschEspañolFrançaisItaliano日本語한국어Norsk BokmålPolskiPortuguês (Brasil)РусскийไทยTürkçe简体中文繁體中文 

© [Anomaly](https://anoma.ly)

Last updated: Jul 16, 2026
```

---

## Assistant (Plan · GLM-5 · 54.9s)

_Thinking:_

现在我对opencode有了基本了解。从文档中我看到：

1. OpenCode使用AI SDK和Models.dev来支持75+ LLM providers
2. 可以通过配置文件来配置provider，包括baseURL等选项
3. OpenCode支持自定义provider，可以使用`@ai-sdk/openai-compatible`来连接任何OpenAI兼容的API
4. 有一个LLM Gateway provider示例

用户想要实现一个LLM网关，能够拦截opencode发送给LLM的原始请求并转发给已注册的LLM模型。这实际上就是一个proxy/gateway服务。

让我思考一下设计方案：

**核心功能**：
1. 拦截opencode发送给LLM的请求（通过提供OpenAI兼容的API端点）
2. 将请求转发给已注册的LLM模型
3. 支持多种LLM provider（OpenAI、Anthropic、DeepSeek等）
4. 支持流式响应

**技术方案**：
- 使用Python/FastAPI或Go实现HTTP代理服务
- 提供OpenAI兼容的API接口（/v1/chat/completions等）
- 支持请求转发和响应流式传输
- 支持模型注册和路由

让我问用户一些关键问题来明确需求。

根据文档，OpenCode支持自定义provider，可以使用OpenAI兼容的API。我需要了解一些关键需求来设计网关：

**Tool: question**

**Input:**
```json
{
  "questions": [
    {
      "question": "你希望使用什么语言/框架来实现这个LLM网关？",
      "header": "技术栈",
      "options": [
        {
          "label": "Python + FastAPI",
          "description": "快速开发，丰富的LLM SDK生态（如litellm）"
        },
        {
          "label": "Go",
          "description": "高性能，适合生产环境部署"
        },
        {
          "label": "TypeScript/Node.js",
          "description": "与OpenCode技术栈一致"
        }
      ],
      "multiple": false
    },
    {
      "question": "网关需要支持哪些核心功能？",
      "header": "功能需求",
      "options": [
        {
          "label": "请求转发 + 负载均衡",
          "description": "基础代理功能，将请求路由到不同模型"
        },
        {
          "label": "请求/响应日志记录",
          "description": "记录所有请求和响应用于调试分析"
        },
        {
          "label": "请求修改/拦截",
          "description": "在转发前修改请求内容（如添加system prompt）"
        },
        {
          "label": "多provider支持",
          "description": "支持OpenAI、Anthropic、DeepSeek等多种后端"
        }
      ],
      "multiple": true
    },
    {
      "question": "你希望如何配置模型注册？",
      "header": "配置方式",
      "options": [
        {
          "label": "配置文件 (YAML/JSON)",
          "description": "静态配置文件定义模型映射"
        },
        {
          "label": "API动态注册",
          "description": "通过HTTP API动态添加/删除模型"
        },
        {
          "label": "两者都支持",
          "description": "同时支持静态配置和动态API"
        }
      ],
      "multiple": false
    }
  ]
}
```

**Output:**
```
User has answered your questions: "你希望使用什么语言/框架来实现这个LLM网关？"="Python + FastAPI", "网关需要支持哪些核心功能？"="请求/响应日志记录", "你希望如何配置模型注册？"="配置文件 (YAML/JSON)". You can now continue with the user's answers in mind.
```

---

## Assistant (Plan · GLM-5 · 42.6s)

_Thinking:_

好的，用户选择了：
1. Python + FastAPI
2. 请求/响应日志记录
3. 配置文件 (YAML/JSON)

现在我需要制定一个详细的实现计划。让我基于用户的需求设计网关架构。

**设计方案**：

1. **核心组件**：
   - FastAPI HTTP服务
   - OpenAI兼容的API端点
   - 模型注册和路由
   - 请求/响应日志记录
   - 流式响应支持

2. **目录结构**：
   ```
   vllm-proxy/
   ├── app/
   │   ├── __init__.py
   │   ├── main.py          # FastAPI应用入口
   │   ├── config.py        # 配置加载
   │   ├── models.py        # 模型注册管理
   │   ├── routes/
   │   │   ├── __init__.py
   │   │   └── v1.py        # OpenAI兼容的API路由
   │   ├── services/
   │   │   ├── __init__.py
   │   │   ├── proxy.py     # 请求代理服务
   │   │   └── logger.py    # 日志服务
   │   └── schemas/
   │       ├── __init__.py
   │       └── openai.py    # OpenAI请求/响应模型
   ├── config.yaml          # 模型配置文件
   ├── requirements.txt
   └── README.md
   ```

3. **配置文件格式**：
   ```yaml
   server:
     host: 0.0.0.0
     port: 8000
   
   models:
     - name: gpt-4
       provider: openai
       api_key: ${OPENAI_API_KEY}
       base_url: https://api.openai.com/v1
   
     - name: claude-3-sonnet
       provider: anthropic
       api_key: ${ANTHROPIC_API_KEY}
       base_url: https://api.anthropic.com/v1
   
   logging:
     enabled: true
     path: ./logs
   ```

4. **API端点**：
   - POST /v1/chat/completions
   - POST /v1/completions
   - GET /v1/models
   - GET /health

让我继续设计详细的实现计划。

根据你的需求，我来制定详细的实现计划：

---

## LLM网关实现计划

### 架构概览

```
┌─────────────┐     ┌──────────────────────┐     ┌─────────────────┐
│  OpenCode   │────▶│  vllm-proxy (网关)    │────▶│  LLM Providers  │
│             │     │  - 拦截请求           │     │  - OpenAI       │
│             │     │  - 记录日志           │     │  - Anthropic    │
│             │     │  - 转发请求           │     │  - DeepSeek     │
│             │     │  - 流式响应           │     │  - ...          │
└─────────────┘     └──────────────────────┘     └─────────────────┘
```

### 项目结构

```
vllm-proxy/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI入口
│   ├── config.py            # 配置加载（YAML）
│   ├── models.py            # 模型注册管理
│   ├── routes/
│   │   ├── __init__.py
│   │   └── v1.py            # OpenAI兼容API路由
│   ├── services/
│   │   ├── __init__.py
│   │   ├── proxy.py         # 请求代理转发
│   │   └── logger.py        # 请求/响应日志记录
│   └── schemas/
│       ├── __init__.py
│       └── openai.py        # Pydantic模型定义
├── logs/                    # 日志目录
├── config.yaml              # 模型配置文件
├── requirements.txt
└── README.md
```

### 核心功能模块

| 模块 | 功能 |
|------|------|
| `config.py` | 加载YAML配置，支持环境变量替换 |
| `models.py` | 管理已注册模型，支持动态映射 |
| `proxy.py` | HTTP请求转发，支持流式/非流式响应 |
| `logger.py` | 记录请求body、响应、耗时、token使用量 |
| `v1.py` | 实现 `/v1/chat/completions`、`/v1/models` 等端点 |

### API端点设计

| 端点 | 方法 | 说明 |
|------|------|------|
| `/v1/chat/completions` | POST | 聊天补全（核心） |
| `/v1/completions` | POST | 文本补全 |
| `/v1/models` | GET | 列出已注册模型 |
| `/health` | GET | 健康检查 |

### 配置文件格式

```yaml
server:
  host: 0.0.0.0
  port: 8000

models:
  gpt-4o:
    provider: openai
    api_key: ${OPENAI_API_KEY}
    base_url: https://api.openai.com/v1
    
  deepseek-chat:
    provider: deepseek
    api_key: ${DEEPSEEK_API_KEY}
    base_url: https://api.deepseek.com/v1

logging:
  enabled: true
  level: INFO
  path: ./logs
  format: json  # json 或 text
```

### OpenCode集成方式

在OpenCode中配置网关：

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "vllm-proxy": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "vLLM Proxy",
      "options": {
        "baseURL": "http://localhost:8000/v1"
      },
      "models": {
        "gpt-4o": { "name": "GPT-4o (proxy)" },
        "deepseek-chat": { "name": "DeepSeek Chat" }
      }
    }
  }
}
```

### 日志记录格式

```json
{
  "timestamp": "2026-07-17T10:30:00Z",
  "request_id": "abc-123",
  "model": "gpt-4o",
  "provider": "openai",
  "request": {
    "messages": [...],
    "temperature": 0.7,
    "stream": true
  },
  "response_status": 200,
  "latency_ms": 1250,
  "tokens": {
    "prompt": 150,
    "completion": 320,
    "total": 470
  }
}
```

---

### 实现步骤

1. **初始化项目结构** - 创建目录和基础文件
2. **实现配置模块** - YAML加载 + 环境变量支持
3. **实现模型注册** - 模型配置解析和路由映射
4. **实现代理服务** - HTTP转发 + 流式响应处理
5. **实现日志记录** - 请求/响应完整记录
6. **实现API路由** - OpenAI兼容端点
7. **测试验证** - 与OpenCode集成测试

---

这个计划是否符合你的预期？有需要调整或补充的地方吗？

---

## User

开始实现

---

## Assistant (Build · GLM-5 · 10.8s)

_Thinking:_

用户确认开始实现。我需要按照计划创建项目结构和实现各个模块。让我开始创建文件：

1. 首先创建项目结构
2. 实现各个模块

让我开始实现。

开始实现LLM网关。

**Tool: todowrite**

**Input:**
```json
{
  "todos": [
    {
      "content": "创建项目结构和基础文件",
      "status": "in_progress",
      "priority": "high"
    },
    {
      "content": "实现配置模块 (config.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现模型注册管理 (models.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现Pydantic模型定义 (schemas/openai.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现请求代理服务 (services/proxy.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现日志记录服务 (services/logger.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现API路由 (routes/v1.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现FastAPI入口 (main.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "创建配置文件和文档",
      "status": "pending",
      "priority": "medium"
    }
  ]
}
```

**Output:**
```
[
  {
    "content": "创建项目结构和基础文件",
    "status": "in_progress",
    "priority": "high"
  },
  {
    "content": "实现配置模块 (config.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现模型注册管理 (models.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现Pydantic模型定义 (schemas/openai.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现请求代理服务 (services/proxy.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现日志记录服务 (services/logger.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现API路由 (routes/v1.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现FastAPI入口 (main.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "创建配置文件和文档",
    "status": "pending",
    "priority": "medium"
  }
]
```

---

## Assistant (Build · GLM-5 · 4.1s)

_Thinking:_

让我开始创建项目结构和各个文件。我将并行创建多个文件以提高效率。

**Tool: bash**

**Input:**
```json
{
  "command": "New-Item -ItemType Directory -Path \"app/routes\", \"app/services\", \"app/schemas\", \"logs\" -Force",
  "workdir": "D:\\03-my-code\\vllm-proxy"
}
```

**Output:**
```


    Ŀ¼: D:\03-my-code\vllm-proxy\app


Mode                 LastWriteTime         Length Name                                                                 
----                 -------------         ------ ----                                                                 
d-----         2026/7/17      7:48                routes                                                               
d-----         2026/7/17      7:48                services                                                             
d-----         2026/7/17      7:48                schemas                                                              


    Ŀ¼: D:\03-my-code\vllm-proxy


Mode                 LastWriteTime         Length Name                                                                 
----                 -------------         ------ ----                                                                 
d-----         2026/7/17      7:48                logs                                                                 



```

---

## Assistant (Build · GLM-5 · 6.6s)

_Thinking:_

目录已创建，现在开始创建文件。我将并行创建多个文件。

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\__init__.py",
  "content": ""
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\routes\\__init__.py",
  "content": ""
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\services\\__init__.py",
  "content": ""
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\schemas\\__init__.py",
  "content": ""
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\requirements.txt",
  "content": "fastapi>=0.109.0\nuvicorn[standard]>=0.27.0\nhttpx>=0.26.0\npyyaml>=6.0\npydantic>=2.5.0\npython-dotenv>=1.0.0"
}
```

**Output:**
```
Wrote file successfully.
```

---

## Assistant (Build · GLM-5 · 22.4s)

_Thinking:_

基础文件创建完成，现在继续实现各个模块。我将更新todo并开始实现config.py。

**Tool: todowrite**

**Input:**
```json
{
  "todos": [
    {
      "content": "创建项目结构和基础文件",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现配置模块 (config.py)",
      "status": "in_progress",
      "priority": "high"
    },
    {
      "content": "实现模型注册管理 (models.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现Pydantic模型定义 (schemas/openai.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现请求代理服务 (services/proxy.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现日志记录服务 (services/logger.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现API路由 (routes/v1.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "实现FastAPI入口 (main.py)",
      "status": "pending",
      "priority": "high"
    },
    {
      "content": "创建配置文件和文档",
      "status": "pending",
      "priority": "medium"
    }
  ]
}
```

**Output:**
```
[
  {
    "content": "创建项目结构和基础文件",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现配置模块 (config.py)",
    "status": "in_progress",
    "priority": "high"
  },
  {
    "content": "实现模型注册管理 (models.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现Pydantic模型定义 (schemas/openai.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现请求代理服务 (services/proxy.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现日志记录服务 (services/logger.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现API路由 (routes/v1.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "实现FastAPI入口 (main.py)",
    "status": "pending",
    "priority": "high"
  },
  {
    "content": "创建配置文件和文档",
    "status": "pending",
    "priority": "medium"
  }
]
```

**Tool: write**

**Input:**
```json
{
  "content": "import os\nimport re\nfrom pathlib import Path\nfrom typing import Any, Optional\n\nimport yaml\nfrom pydantic import BaseModel\n\n\nclass ServerConfig(BaseModel):\n    host: str = \"0.0.0.0\"\n    port: int = 8000\n\n\nclass LoggingConfig(BaseModel):\n    enabled: bool = True\n    level: str = \"INFO\"\n    path: str = \"./logs\"\n    format: str = \"json\"\n\n\nclass ModelConfig(BaseModel):\n    provider: str\n    api_key: str\n    base_url: str\n    extra: dict[str, Any] = {}\n\n\nclass Config(BaseModel):\n    server: ServerConfig = ServerConfig()\n    models: dict[str, ModelConfig] = {}\n    logging: LoggingConfig = LoggingConfig()\n\n\ndef substitute_env_vars(value: str) -> str:\n    pattern = r'\\$\\{([^}]+)\\}'\n    \n    def replacer(match):\n        var_name = match.group(1)\n        return os.environ.get(var_name, \"\")\n    \n    return re.sub(pattern, replacer, value)\n\n\ndef substitute_dict_env_vars(d: dict) -> dict:\n    result = {}\n    for key, value in d.items():\n        if isinstance(value, str):\n            result[key] = substitute_env_vars(value)\n        elif isinstance(value, dict):\n            result[key] = substitute_dict_env_vars(value)\n        else:\n            result[key] = value\n    return result\n\n\n_config: Optional[Config] = None\n\n\ndef load_config(config_path: Optional[str] = None) -> Config:\n    global _config\n    \n    if config_path is None:\n        config_path = os.environ.get(\"VLLM_PROXY_CONFIG\", \"config.yaml\")\n    \n    path = Path(config_path)\n    if not path.exists():\n        raise FileNotFoundError(f\"Config file not found: {config_path}\")\n    \n    with open(path, \"r\", encoding=\"utf-8\") as f:\n        raw_config = yaml.safe_load(f)\n    \n    raw_config = substitute_dict_env_vars(raw_config)\n    \n    models = {}\n    for model_name, model_cfg in raw_config.get(\"models\", {}).items():\n        models[model_name] = ModelConfig(**model_cfg)\n    \n    _config = Config(\n        server=ServerConfig(**raw_config.get(\"server\", {})),\n        models=models,\n        logging=LoggingConfig(**raw_config.get(\"logging\", {})),\n    )\n    \n    return _config\n\n\ndef get_config() -> Config:\n    global _config\n    if _config is None:\n        _config = load_config()\n    return _config\n\n\ndef reload_config(config_path: Optional[str] = None) -> Config:\n    global _config\n    _config = None\n    return load_config(config_path)",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\config.py"
}
```

**Output:**
```
Wrote file successfully.
```

---

## Assistant (Build · GLM-5 · 70.3s)

_Thinking:_

继续实现其他模块。我将并行创建多个文件。

**Tool: write**

**Input:**
```json
{
  "content": "from dataclasses import dataclass\nfrom typing import Optional\n\nfrom app.config import Config, ModelConfig, get_config\n\n\n@dataclass\nclass RegisteredModel:\n    name: str\n    provider: str\n    api_key: str\n    base_url: str\n    extra: dict\n\n\nclass ModelRegistry:\n    def __init__(self):\n        self._models: dict[str, RegisteredModel] = {}\n        self._load_from_config()\n    \n    def _load_from_config(self) -> None:\n        config = get_config()\n        for name, cfg in config.models.items():\n            self._models[name] = RegisteredModel(\n                name=name,\n                provider=cfg.provider,\n                api_key=cfg.api_key,\n                base_url=cfg.base_url,\n                extra=cfg.extra,\n            )\n    \n    def get_model(self, model_name: str) -> Optional[RegisteredModel]:\n        return self._models.get(model_name)\n    \n    def list_models(self) -> list[RegisteredModel]:\n        return list(self._models.values())\n    \n    def model_exists(self, model_name: str) -> bool:\n        return model_name in self._models\n    \n    def reload(self) -> None:\n        from app.config import reload_config\n        reload_config()\n        self._models.clear()\n        self._load_from_config()\n\n\n_registry: Optional[ModelRegistry] = None\n\n\ndef get_registry() -> ModelRegistry:\n    global _registry\n    if _registry is None:\n        _registry = ModelRegistry()\n    return _registry",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\models.py"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "import json\nfrom datetime import datetime\nfrom pathlib import Path\nfrom typing import Any, Optional\nimport uuid\n\nfrom app.config import get_config\n\n\nclass RequestLogger:\n    def __init__(self):\n        self._init_logger()\n    \n    def _init_logger(self) -> None:\n        config = get_config()\n        if not config.logging.enabled:\n            return\n        \n        log_path = Path(config.logging.path)\n        log_path.mkdir(parents=True, exist_ok=True)\n    \n    def _get_log_file(self) -> Path:\n        config = get_config()\n        date_str = datetime.now().strftime(\"%Y-%m-%d\")\n        return Path(config.logging.path) / f\"requests-{date_str}.jsonl\"\n    \n    def log_request(\n        self,\n        request_id: str,\n        model: str,\n        provider: str,\n        request_body: dict[str, Any],\n        response_status: int,\n        response_body: Optional[dict[str, Any]] = None,\n        latency_ms: float = 0,\n        tokens: Optional[dict[str, int]] = None,\n        error: Optional[str] = None,\n    ) -> None:\n        config = get_config()\n        if not config.logging.enabled:\n            return\n        \n        log_entry = {\n            \"timestamp\": datetime.now().isoformat(),\n            \"request_id\": request_id,\n            \"model\": model,\n            \"provider\": provider,\n            \"request\": {\n                \"messages\": request_body.get(\"messages\", []),\n                \"temperature\": request_body.get(\"temperature\"),\n                \"max_tokens\": request_body.get(\"max_tokens\"),\n                \"stream\": request_body.get(\"stream\", False),\n            },\n            \"response_status\": response_status,\n            \"latency_ms\": round(latency_ms, 2),\n        }\n        \n        if response_body:\n            log_entry[\"response\"] = response_body\n        \n        if tokens:\n            log_entry[\"tokens\"] = tokens\n        \n        if error:\n            log_entry[\"error\"] = error\n        \n        self._write_log(log_entry)\n    \n    def log_streaming_chunk(\n        self,\n        request_id: str,\n        chunk: str,\n    ) -> None:\n        config = get_config()\n        if not config.logging.enabled:\n            return\n        \n        log_entry = {\n            \"timestamp\": datetime.now().isoformat(),\n            \"request_id\": request_id,\n            \"event\": \"stream_chunk\",\n            \"chunk\": chunk,\n        }\n        \n        self._write_log(log_entry)\n    \n    def _write_log(self, entry: dict[str, Any]) -> None:\n        log_file = self._get_log_file()\n        with open(log_file, \"a\", encoding=\"utf-8\") as f:\n            f.write(json.dumps(entry, ensure_ascii=False) + \"\\n\")\n\n\n_logger: Optional[RequestLogger] = None\n\n\ndef get_logger() -> RequestLogger:\n    global _logger\n    if _logger is None:\n        _logger = RequestLogger()\n    return _logger\n\n\ndef generate_request_id() -> str:\n    return str(uuid.uuid4())[:8]",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\services\\logger.py"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "import json\nimport time\nfrom typing import Any, AsyncGenerator, Optional\n\nimport httpx\n\nfrom app.models import RegisteredModel\nfrom app.services.logger import RequestLogger, generate_request_id, get_logger\n\n\nclass ProxyService:\n    def __init__(self):\n        self._client: Optional[httpx.AsyncClient] = None\n        self._logger = get_logger()\n    \n    async def _get_client(self) -> httpx.AsyncClient:\n        if self._client is None:\n            self._client = httpx.AsyncClient(timeout=300.0)\n        return self._client\n    \n    async def close(self) -> None:\n        if self._client:\n            await self._client.aclose()\n            self._client = None\n    \n    async def forward_request(\n        self,\n        model: RegisteredModel,\n        request_body: dict[str, Any],\n    ) -> tuple[int, dict[str, Any], float]:\n        request_id = generate_request_id()\n        start_time = time.time()\n        \n        client = await self._get_client()\n        \n        url = f\"{model.base_url.rstrip('/')}/chat/completions\"\n        \n        headers = {\n            \"Content-Type\": \"application/json\",\n            \"Authorization\": f\"Bearer {model.api_key}\",\n        }\n        \n        if model.provider == \"anthropic\":\n            headers[\"anthropic-version\"] = \"2023-06-01\"\n            url = f\"{model.base_url.rstrip('/')}/messages\"\n            request_body = self._convert_to_anthropic(request_body)\n        \n        try:\n            response = await client.post(\n                url,\n                json=request_body,\n                headers=headers,\n            )\n            \n            latency_ms = (time.time() - start_time) * 1000\n            \n            try:\n                response_body = response.json()\n            except Exception:\n                response_body = {\"raw\": response.text}\n            \n            self._logger.log_request(\n                request_id=request_id,\n                model=model.name,\n                provider=model.provider,\n                request_body=request_body,\n                response_status=response.status_code,\n                response_body=response_body,\n                latency_ms=latency_ms,\n                tokens=self._extract_tokens(response_body),\n            )\n            \n            return response.status_code, response_body, latency_ms\n            \n        except Exception as e:\n            latency_ms = (time.time() - start_time) * 1000\n            self._logger.log_request(\n                request_id=request_id,\n                model=model.name,\n                provider=model.provider,\n                request_body=request_body,\n                response_status=500,\n                latency_ms=latency_ms,\n                error=str(e),\n            )\n            raise\n    \n    async def forward_streaming_request(\n        self,\n        model: RegisteredModel,\n        request_body: dict[str, Any],\n    ) -> AsyncGenerator[str, None]:\n        request_id = generate_request_id()\n        start_time = time.time()\n        \n        client = await self._get_client()\n        \n        url = f\"{model.base_url.rstrip('/')}/chat/completions\"\n        \n        headers = {\n            \"Content-Type\": \"application/json\",\n            \"Authorization\": f\"Bearer {model.api_key}\",\n        }\n        \n        if model.provider == \"anthropic\":\n            headers[\"anthropic-version\"] = \"2023-06-01\"\n            url = f\"{model.base_url.rstrip('/')}/messages\"\n            request_body = self._convert_to_anthropic(request_body)\n            request_body[\"stream\"] = True\n        \n        request_body[\"stream\"] = True\n        \n        full_response = \"\"\n        tokens_info = {}\n        \n        try:\n            async with client.stream(\n                \"POST\",\n                url,\n                json=request_body,\n                headers=headers,\n            ) as response:\n                async for line in response.aiter_lines():\n                    if line.startswith(\"data: \"):\n                        data = line[6:]\n                        if data == \"[DONE]\":\n                            yield \"data: [DONE]\\n\\n\"\n                            break\n                        try:\n                            chunk_data = json.loads(data)\n                            full_response += data\n                            yield f\"data: {data}\\n\\n\"\n                        except json.JSONDecodeError:\n                            continue\n                    elif line:\n                        yield f\"{line}\\n\"\n            \n            latency_ms = (time.time() - start_time) * 1000\n            \n            self._logger.log_request(\n                request_id=request_id,\n                model=model.name,\n                provider=model.provider,\n                request_body=request_body,\n                response_status=200,\n                response_body={\"streamed\": True, \"chunks_count\": len(full_response.split(\"data: \"))},\n                latency_ms=latency_ms,\n                tokens=tokens_info,\n            )\n            \n        except Exception as e:\n            latency_ms = (time.time() - start_time) * 1000\n            self._logger.log_request(\n                request_id=request_id,\n                model=model.name,\n                provider=model.provider,\n                request_body=request_body,\n                response_status=500,\n                latency_ms=latency_ms,\n                error=str(e),\n            )\n            raise\n    \n    def _convert_to_anthropic(self, openai_body: dict[str, Any]) -> dict[str, Any]:\n        messages = openai_body.get(\"messages\", [])\n        \n        system = None\n        filtered_messages = []\n        for msg in messages:\n            if msg.get(\"role\") == \"system\":\n                system = msg.get(\"content\")\n            else:\n                filtered_messages.append(msg)\n        \n        anthropic_body = {\n            \"model\": openai_body.get(\"model\"),\n            \"messages\": filtered_messages,\n            \"max_tokens\": openai_body.get(\"max_tokens\", 4096),\n        }\n        \n        if system:\n            anthropic_body[\"system\"] = system\n        \n        if \"temperature\" in openai_body:\n            anthropic_body[\"temperature\"] = openai_body[\"temperature\"]\n        \n        if \"top_p\" in openai_body:\n            anthropic_body[\"top_p\"] = openai_body[\"top_p\"]\n        \n        if \"stream\" in openai_body:\n            anthropic_body[\"stream\"] = openai_body[\"stream\"]\n        \n        return anthropic_body\n    \n    def _extract_tokens(self, response_body: dict[str, Any]) -> Optional[dict[str, int]]:\n        usage = response_body.get(\"usage\", {})\n        if usage:\n            return {\n                \"prompt\": usage.get(\"prompt_tokens\", 0),\n                \"completion\": usage.get(\"completion_tokens\", 0),\n                \"total\": usage.get(\"total_tokens\", 0),\n            }\n        return None\n\n\n_proxy: Optional[ProxyService] = None\n\n\ndef get_proxy() -> ProxyService:\n    global _proxy\n    if _proxy is None:\n        _proxy = ProxyService()\n    return _proxy",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\services\\proxy.py"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "from typing import Any, Optional\n\nfrom pydantic import BaseModel, Field\n\n\nclass ChatMessage(BaseModel):\n    role: str\n    content: str | list[Any]\n    name: Optional[str] = None\n\n\nclass ChatCompletionRequest(BaseModel):\n    model: str\n    messages: list[ChatMessage]\n    temperature: Optional[float] = None\n    top_p: Optional[float] = None\n    n: Optional[int] = None\n    stream: Optional[bool] = False\n    stop: Optional[str | list[str]] = None\n    max_tokens: Optional[int] = None\n    presence_penalty: Optional[float] = None\n    frequency_penalty: Optional[float] = None\n    logit_bias: Optional[dict[str, float]] = None\n    user: Optional[str] = None\n\n\nclass ChatCompletionChoice(BaseModel):\n    index: int\n    message: dict[str, Any]\n    finish_reason: str\n\n\nclass Usage(BaseModel):\n    prompt_tokens: int\n    completion_tokens: int\n    total_tokens: int\n\n\nclass ChatCompletionResponse(BaseModel):\n    id: str\n    object: str = \"chat.completion\"\n    created: int\n    model: str\n    choices: list[ChatCompletionChoice]\n    usage: Optional[Usage] = None\n\n\nclass ModelInfo(BaseModel):\n    id: str\n    object: str = \"model\"\n    created: int\n    owned_by: str = \"vllm-proxy\"\n\n\nclass ModelListResponse(BaseModel):\n    object: str = \"list\"\n    data: list[ModelInfo]\n\n\nclass ErrorResponse(BaseModel):\n    error: dict[str, Any]",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\schemas\\openai.py"
}
```

**Output:**
```
Wrote file successfully.
```

---

## Assistant (Build · GLM-5 · 51.8s)

_Thinking:_

现在继续创建API路由和主入口文件。

**Tool: write**

**Input:**
```json
{
  "content": "import time\nimport uuid\n\nfrom fastapi import APIRouter, HTTPException, Request\nfrom fastapi.responses import StreamingResponse\n\nfrom app.models import get_registry\nfrom app.schemas.openai import (\n    ChatCompletionRequest,\n    ChatCompletionResponse,\n    ErrorResponse,\n    ModelInfo,\n    ModelListResponse,\n)\nfrom app.services.proxy import get_proxy\n\nrouter = APIRouter(prefix=\"/v1\")\n\n\n@router.get(\"/models\", response_model=ModelListResponse)\nasync def list_models():\n    registry = get_registry()\n    models = registry.list_models()\n    \n    return ModelListResponse(\n        data=[\n            ModelInfo(\n                id=m.name,\n                created=int(time.time()),\n                owned_by=m.provider,\n            )\n            for m in models\n        ]\n    )\n\n\n@router.post(\"/chat/completions\")\nasync def chat_completions(request: Request):\n    body = await request.json()\n    chat_request = ChatCompletionRequest(**body)\n    \n    registry = get_registry()\n    model = registry.get_model(chat_request.model)\n    \n    if not model:\n        raise HTTPException(\n            status_code=404,\n            detail=f\"Model '{chat_request.model}' not found\",\n        )\n    \n    proxy = get_proxy()\n    request_body = chat_request.model_dump()\n    \n    if chat_request.stream:\n        return StreamingResponse(\n            proxy.forward_streaming_request(model, request_body),\n            media_type=\"text/event-stream\",\n        )\n    \n    status, response, latency = await proxy.forward_request(model, request_body)\n    \n    if status >= 400:\n        raise HTTPException(\n            status_code=status,\n            detail=response.get(\"error\", {}).get(\"message\", \"Unknown error\"),\n        )\n    \n    return response\n\n\n@router.post(\"/completions\")\nasync def completions(request: Request):\n    body = await request.json()\n    registry = get_registry()\n    \n    model_name = body.get(\"model\")\n    if not model_name:\n        raise HTTPException(status_code=400, detail=\"Model is required\")\n    \n    model = registry.get_model(model_name)\n    if not model:\n        raise HTTPException(\n            status_code=404,\n            detail=f\"Model '{model_name}' not found\",\n        )\n    \n    proxy = get_proxy()\n    \n    messages = []\n    if \"prompt\" in body:\n        prompt = body[\"prompt\"]\n        if isinstance(prompt, str):\n            messages = [{\"role\": \"user\", \"content\": prompt}]\n        elif isinstance(prompt, list):\n            messages = [{\"role\": \"user\", \"content\": \" \".join(prompt)}]\n    \n    chat_body = {\n        \"model\": model_name,\n        \"messages\": messages,\n        \"temperature\": body.get(\"temperature\"),\n        \"max_tokens\": body.get(\"max_tokens\"),\n        \"stream\": body.get(\"stream\", False),\n    }\n    \n    if body.get(\"stream\"):\n        return StreamingResponse(\n            proxy.forward_streaming_request(model, chat_body),\n            media_type=\"text/event-stream\",\n        )\n    \n    status, response, latency = await proxy.forward_request(model, chat_body)\n    \n    if status >= 400:\n        raise HTTPException(\n            status_code=status,\n            detail=response.get(\"error\", {}).get(\"message\", \"Unknown error\"),\n        )\n    \n    return response",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\routes\\v1.py"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "import logging\nimport sys\nfrom contextlib import asynccontextmanager\n\nfrom fastapi import FastAPI\nfrom fastapi.middleware.cors import CORSMiddleware\n\nfrom app.config import get_config\nfrom app.routes import v1\nfrom app.services.proxy import get_proxy\n\n\ndef setup_logging():\n    config = get_config()\n    log_level = getattr(logging, config.logging.level.upper(), logging.INFO)\n    \n    logging.basicConfig(\n        level=log_level,\n        format=\"%(asctime)s - %(name)s - %(levelname)s - %(message)s\",\n        handlers=[logging.StreamHandler(sys.stdout)],\n    )\n\n\n@asynccontextmanager\nasync def lifespan(app: FastAPI):\n    setup_logging()\n    config = get_config()\n    logging.info(f\"Starting vLLM Proxy on {config.server.host}:{config.server.port}\")\n    logging.info(f\"Registered models: {list(config.models.keys())}\")\n    \n    yield\n    \n    proxy = get_proxy()\n    await proxy.close()\n    logging.info(\"vLLM Proxy stopped\")\n\n\ndef create_app() -> FastAPI:\n    config = get_config()\n    \n    app = FastAPI(\n        title=\"vLLM Proxy\",\n        description=\"LLM Gateway for OpenCode\",\n        version=\"1.0.0\",\n        lifespan=lifespan,\n    )\n    \n    app.add_middleware(\n        CORSMiddleware,\n        allow_origins=[\"*\"],\n        allow_credentials=True,\n        allow_methods=[\"*\"],\n        allow_headers=[\"*\"],\n    )\n    \n    app.include_router(v1.router)\n    \n    @app.get(\"/health\")\n    async def health():\n        return {\"status\": \"ok\"}\n    \n    @app.get(\"/\")\n    async def root():\n        return {\n            \"name\": \"vLLM Proxy\",\n            \"version\": \"1.0.0\",\n            \"docs\": \"/docs\",\n        }\n    \n    return app\n\n\napp = create_app()\n\n\nif __name__ == \"__main__\":\n    import uvicorn\n    \n    config = get_config()\n    uvicorn.run(\n        \"app.main:app\",\n        host=config.server.host,\n        port=config.server.port,\n        reload=True,\n    )",
  "filePath": "D:\\03-my-code\\vllm-proxy\\app\\main.py"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "server:\n  host: 0.0.0.0\n  port: 8000\n\nmodels:\n  gpt-4o:\n    provider: openai\n    api_key: ${OPENAI_API_KEY}\n    base_url: https://api.openai.com/v1\n    \n  deepseek-chat:\n    provider: deepseek\n    api_key: ${DEEPSEEK_API_KEY}\n    base_url: https://api.deepseek.com/v1\n\nlogging:\n  enabled: true\n  level: INFO\n  path: ./logs\n  format: json",
  "filePath": "D:\\03-my-code\\vllm-proxy\\config.yaml"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": "# vLLM Proxy\n\nLLM网关，用于拦截和转发OpenCode发送给LLM的请求。\n\n## 功能特性\n\n- OpenAI兼容的API接口\n- 支持多LLM Provider（OpenAI、DeepSeek、Anthropic等）\n- 请求/响应日志记录\n- 流式响应支持\n\n## 快速开始\n\n### 1. 安装依赖\n\n```bash\npip install -r requirements.txt\n```\n\n### 2. 配置环境变量\n\n```bash\nexport OPENAI_API_KEY=your-openai-api-key\nexport DEEPSEEK_API_KEY=your-deepseek-api-key\n```\n\n### 3. 配置模型\n\n编辑 `config.yaml` 文件，添加需要代理的模型：\n\n```yaml\nmodels:\n  gpt-4o:\n    provider: openai\n    api_key: ${OPENAI_API_KEY}\n    base_url: https://api.openai.com/v1\n    \n  deepseek-chat:\n    provider: deepseek\n    api_key: ${DEEPSEEK_API_KEY}\n    base_url: https://api.deepseek.com/v1\n```\n\n### 4. 启动服务\n\n```bash\npython -m app.main\n```\n\n或使用 uvicorn：\n\n```bash\nuvicorn app.main:app --host 0.0.0.0 --port 8000\n```\n\n## OpenCode 集成\n\n在 OpenCode 配置文件中添加：\n\n```json\n{\n  \"$schema\": \"https://opencode.ai/config.json\",\n  \"provider\": {\n    \"vllm-proxy\": {\n      \"npm\": \"@ai-sdk/openai-compatible\",\n      \"name\": \"vLLM Proxy\",\n      \"options\": {\n        \"baseURL\": \"http://localhost:8000/v1\"\n      },\n      \"models\": {\n        \"gpt-4o\": { \"name\": \"GPT-4o (proxy)\" },\n        \"deepseek-chat\": { \"name\": \"DeepSeek Chat\" }\n      }\n    }\n  }\n}\n```\n\n## API 端点\n\n| 端点 | 方法 | 说明 |\n|------|------|------|\n| `/v1/chat/completions` | POST | 聊天补全 |\n| `/v1/completions` | POST | 文本补全 |\n| `/v1/models` | GET | 列出已注册模型 |\n| `/health` | GET | 健康检查 |\n\n## 日志\n\n请求日志保存在 `logs/` 目录下，格式为 JSON Lines：\n\n```json\n{\n  \"timestamp\": \"2026-07-17T10:30:00Z\",\n  \"request_id\": \"abc-123\",\n  \"model\": \"gpt-4o\",\n  \"provider\": \"openai\",\n  \"request\": { ... },\n  \"response_status\": 200,\n  \"latency_ms\": 1250,\n  \"tokens\": { \"prompt\": 150, \"completion\": 320, \"total\": 470 }\n}\n```",
  "filePath": "D:\\03-my-code\\vllm-proxy\\README.md"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: write**

**Input:**
```json
{
  "content": ".env\n__pycache__/\n*.py[cod]\n*$py.class\nlogs/*.jsonl\n*.log",
  "filePath": "D:\\03-my-code\\vllm-proxy\\.gitignore"
}
```

**Output:**
```
Wrote file successfully.
```

---

## Assistant (Build · GLM-5 · 26.2s)

_Thinking:_

所有文件已创建完成。现在更新todo状态并安装依赖进行测试。

**Tool: todowrite**

**Input:**
```json
{
  "todos": [
    {
      "content": "创建项目结构和基础文件",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现配置模块 (config.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现模型注册管理 (models.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现Pydantic模型定义 (schemas/openai.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现请求代理服务 (services/proxy.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现日志记录服务 (services/logger.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现API路由 (routes/v1.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现FastAPI入口 (main.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "创建配置文件和文档",
      "status": "completed",
      "priority": "medium"
    },
    {
      "content": "安装依赖并验证",
      "status": "in_progress",
      "priority": "high"
    }
  ]
}
```

**Output:**
```
[
  {
    "content": "创建项目结构和基础文件",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现配置模块 (config.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现模型注册管理 (models.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现Pydantic模型定义 (schemas/openai.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现请求代理服务 (services/proxy.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现日志记录服务 (services/logger.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现API路由 (routes/v1.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现FastAPI入口 (main.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "创建配置文件和文档",
    "status": "completed",
    "priority": "medium"
  },
  {
    "content": "安装依赖并验证",
    "status": "in_progress",
    "priority": "high"
  }
]
```

**Tool: bash**

**Input:**
```json
{
  "command": "pip install -r requirements.txt --quiet",
  "workdir": "D:\\03-my-code\\vllm-proxy",
  "timeout": 120000
}
```

**Output:**
```

[notice] A new release of pip is available: 25.0.1 -> 26.1.2
[notice] To update, run: python.exe -m pip install --upgrade pip

```

---

## Assistant (Build · GLM-5 · 7.4s)

_Thinking:_

依赖安装成功。现在让我创建一个测试配置文件来验证服务能否启动。我需要创建一个不依赖真实API key的测试配置。

**Tool: write**

**Input:**
```json
{
  "content": "server:\n  host: 0.0.0.0\n  port: 8000\n\nmodels:\n  test-model:\n    provider: openai\n    api_key: test-key\n    base_url: https://api.openai.com/v1\n\nlogging:\n  enabled: true\n  level: INFO\n  path: ./logs\n  format: json",
  "filePath": "D:\\03-my-code\\vllm-proxy\\config.test.yaml"
}
```

**Output:**
```
Wrote file successfully.
```

**Tool: bash**

**Input:**
```json
{
  "command": "$env:VLLM_PROXY_CONFIG=\"config.test.yaml\"; python -c \"from app.config import load_config; c = load_config(); print(f'Config loaded: {len(c.models)} models'); print(f'Models: {list(c.models.keys())}')\"",
  "workdir": "D:\\03-my-code\\vllm-proxy"
}
```

**Output:**
```
Config loaded: 1 models
Models: ['test-model']

```

---

## Assistant (Build · GLM-5 · 8.1s)

_Thinking:_

配置模块工作正常。现在验证模型注册和FastAPI应用。

**Tool: bash**

**Input:**
```json
{
  "command": "$env:VLLM_PROXY_CONFIG=\"config.test.yaml\"; python -c \"from app.main import app; print('FastAPI app created successfully'); print(f'Routes: {[r.path for r in app.routes]}')\"",
  "workdir": "D:\\03-my-code\\vllm-proxy"
}
```

**Output:**
```
Traceback (most recent call last):
FastAPI app created successfully
  File "<string>", line 1, in <module>
    from app.main import app; print('FastAPI app created successfully'); print(f'Routes: {[r.path for r in app.routes]}')
                                                                                           ^^^^^^
AttributeError: '_IncludedRouter' object has no attribute 'path'

```

---

## Assistant (Build · GLM-5 · 4.2s)

_Thinking:_

FastAPI应用创建成功，只是路由遍历方式不对。让我用正确的方式验证。

**Tool: bash**

**Input:**
```json
{
  "command": "$env:VLLM_PROXY_CONFIG=\"config.test.yaml\"; python -c \"from app.main import app; print('FastAPI app created successfully'); print('OpenAPI docs:', app.openapi_url)\"",
  "workdir": "D:\\03-my-code\\vllm-proxy"
}
```

**Output:**
```
FastAPI app created successfully
OpenAPI docs: /openapi.json

```

---

## Assistant (Build · GLM-5 · 9.5s)

_Thinking:_

一切正常。让我更新todo并显示最终的项目结构。

**Tool: todowrite**

**Input:**
```json
{
  "todos": [
    {
      "content": "创建项目结构和基础文件",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现配置模块 (config.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现模型注册管理 (models.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现Pydantic模型定义 (schemas/openai.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现请求代理服务 (services/proxy.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现日志记录服务 (services/logger.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现API路由 (routes/v1.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "实现FastAPI入口 (main.py)",
      "status": "completed",
      "priority": "high"
    },
    {
      "content": "创建配置文件和文档",
      "status": "completed",
      "priority": "medium"
    },
    {
      "content": "安装依赖并验证",
      "status": "completed",
      "priority": "high"
    }
  ]
}
```

**Output:**
```
[
  {
    "content": "创建项目结构和基础文件",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现配置模块 (config.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现模型注册管理 (models.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现Pydantic模型定义 (schemas/openai.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现请求代理服务 (services/proxy.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现日志记录服务 (services/logger.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现API路由 (routes/v1.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "实现FastAPI入口 (main.py)",
    "status": "completed",
    "priority": "high"
  },
  {
    "content": "创建配置文件和文档",
    "status": "completed",
    "priority": "medium"
  },
  {
    "content": "安装依赖并验证",
    "status": "completed",
    "priority": "high"
  }
]
```

**Tool: bash**

**Input:**
```json
{
  "command": "Get-ChildItem -Recurse -Name | Where-Object { $_ -notlike \"__pycache__*\" -and $_ -notlike \"*.pyc\" }",
  "workdir": "D:\\03-my-code\\vllm-proxy"
}
```

**Output:**
```
app
logs
.gitignore
config.test.yaml
config.yaml
README.md
requirements.txt
app\routes
app\schemas
app\services
app\__pycache__
app\config.py
app\main.py
app\models.py
app\__init__.py
app\routes\__pycache__
app\routes\v1.py
app\routes\__init__.py
app\schemas\__pycache__
app\schemas\openai.py
app\schemas\__init__.py
app\services\__pycache__
app\services\logger.py
app\services\proxy.py
app\services\__init__.py

```

---

## Assistant (Build · GLM-5 · 10.0s)

_Thinking:_

实现完成！让我给用户一个简洁的总结。

LLM网关已实现完成！

## 项目结构

```
vllm-proxy/
├── app/
│   ├── main.py          # FastAPI入口
│   ├── config.py        # YAML配置加载
│   ├── models.py        # 模型注册管理
│   ├── routes/v1.py     # OpenAI兼容API
│   ├── services/
│   │   ├── proxy.py     # 请求转发
│   │   └── logger.py    # 日志记录
│   └── schemas/openai.py
├── config.yaml          # 模型配置
└── requirements.txt
```

## 使用方式

**1. 配置环境变量**
```bash
export OPENAI_API_KEY=sk-xxx
export DEEPSEEK_API_KEY=sk-xxx
```

**2. 启动服务**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**3. 在OpenCode中配置**

```json
{
  "provider": {
    "vllm-proxy": {
      "npm": "@ai-sdk/openai-compatible",
      "options": { "baseURL": "http://localhost:8000/v1" },
      "models": {
        "gpt-4o": { "name": "GPT-4o (proxy)" },
        "deepseek-chat": { "name": "DeepSeek Chat" }
      }
    }
  }
}
```

所有请求/响应日志会记录在 `logs/requests-{date}.jsonl`。

---

## User

输出详细设计方案到DESIGN.md

---

## Assistant (Build · GLM-5 · 136.0s)

_Thinking:_

用户希望我将详细设计方案输出到DESIGN.md文件。我需要创建一个详细的设计文档。

**Tool: write**

**Input:**
```json
{
  "filePath": "D:\\03-my-code\\vllm-proxy\\DESIGN.md",
  "content": "# vLLM Proxy 详细设计方案\n\n## 1. 概述\n\n### 1.1 项目背景\n\nvLLM Proxy 是一个 LLM 网关服务，用于拦截 OpenCode 发送给 LLM 的原始请求，并转发给已注册的 LLM 模型。通过提供 OpenAI 兼容的 API 接口，实现对多种 LLM Provider 的统一接入。\n\n### 1.2 核心功能\n\n| 功能 | 描述 |\n|------|------|\n| 请求拦截 | 作为中间层接收 OpenCode 发送的所有 LLM 请求 |\n| 请求转发 | 将请求转发到配置的目标 LLM Provider |\n| 日志记录 | 完整记录请求内容、响应结果、耗时、Token 使用量 |\n| 流式响应 | 支持 SSE (Server-Sent Events) 流式传输 |\n| 多 Provider 支持 | 支持 OpenAI、DeepSeek、Anthropic 等多种后端 |\n\n### 1.3 技术栈\n\n- **语言**: Python 3.10+\n- **Web框架**: FastAPI\n- **HTTP客户端**: httpx (支持异步和流式)\n- **配置管理**: YAML + Pydantic\n- **日志格式**: JSON Lines\n\n---\n\n## 2. 架构设计\n\n### 2.1 整体架构\n\n```\n┌─────────────────────────────────────────────────────────────────────┐\n│                           OpenCode Client                           │\n└─────────────────────────────────────────────────────────────────────┘\n                                    │\n                                    │ HTTP Request (OpenAI API format)\n                                    ▼\n┌─────────────────────────────────────────────────────────────────────┐\n│                         vLLM Proxy Gateway                          │\n│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌───────────┐  │\n│  │   Router    │──│   Proxy     │──│   Logger    │  │  Config   │  │\n│  │  (FastAPI)  │  │  Service    │  │  Service    │  │  Loader   │  │\n│  └─────────────┘  └─────────────┘  └─────────────┘  └───────────┘  │\n│         │                │                │                │        │\n│         └────────────────┴────────────────┴────────────────┘        │\n│                                   │                                  │\n│                          ┌────────┴────────┐                        │\n│                          │  Model Registry │                        │\n│                          │   (路由映射)     │                        │\n│                          └─────────────────┘                        │\n└─────────────────────────────────────────────────────────────────────┘\n                                    │\n                    ┌───────────────┼───────────────┐\n                    │               │               │\n                    ▼               ▼               ▼\n            ┌───────────┐   ┌───────────┐   ┌───────────┐\n            │  OpenAI   │   │ DeepSeek  │   │ Anthropic │\n            │   API     │   │   API     │   │   API     │\n            └───────────┘   └───────────┘   └───────────┘\n```\n\n### 2.2 请求处理流程\n\n```\n┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐    ┌─────────┐\n│ Request │───▶│ Validate│───▶│ Lookup  │───▶│ Forward │───▶│  Log    │\n│ Receive │    │ Request │    │  Model  │    │ Request │    │  Write  │\n└─────────┘    └─────────┘    └─────────┘    └─────────┘    └─────────┘\n                                                    │\n                                                    ▼\n                                            ┌─────────────┐\n                                            │   Response  │\n                                            │   (stream)  │\n                                            └─────────────┘\n```\n\n### 2.3 模块职责\n\n| 模块 | 文件 | 职责 |\n|------|------|------|\n| Config | `config.py` | 加载 YAML 配置，环境变量替换 |\n| Model Registry | `models.py` | 管理已注册模型，提供模型查找 |\n| Router | `routes/v1.py` | OpenAI 兼容 API 端点定义 |\n| Proxy Service | `services/proxy.py` | HTTP 请求转发，流式响应处理 |\n| Logger Service | `services/logger.py` | 请求/响应日志记录 |\n| Schemas | `schemas/openai.py` | Pydantic 数据模型定义 |\n\n---\n\n## 3. 数据模型设计\n\n### 3.1 配置模型\n\n```python\n# 配置层级结构\nConfig\n├── ServerConfig (服务配置)\n│   ├── host: str = \"0.0.0.0\"\n│   └── port: int = 8000\n├── models: dict[str, ModelConfig] (模型配置)\n│   └── ModelConfig\n│       ├── provider: str        # 提供商标识\n│       ├── api_key: str         # API密钥\n│       ├── base_url: str        # API端点\n│       └── extra: dict          # 额外参数\n└── LoggingConfig (日志配置)\n    ├── enabled: bool = True\n    ├── level: str = \"INFO\"\n    ├── path: str = \"./logs\"\n    └── format: str = \"json\"\n```\n\n### 3.2 OpenAI 兼容模型\n\n```python\n# 请求模型\nChatCompletionRequest\n├── model: str                    # 模型名称\n├── messages: list[ChatMessage]   # 对话消息列表\n├── temperature: float?           # 温度参数\n├── max_tokens: int?              # 最大生成token数\n├── stream: bool?                 # 是否流式输出\n└── ...                           # 其他参数\n\n# 消息模型\nChatMessage\n├── role: str                     # 角色: system/user/assistant\n├── content: str | list           # 消息内容\n└── name: str?                    # 可选名称\n\n# 响应模型\nChatCompletionResponse\n├── id: str                       # 响应ID\n├── object: str = \"chat.completion\"\n├── created: int                  # 创建时间戳\n├── model: str                    # 模型名称\n├── choices: list[Choice]         # 生成结果\n└── usage: Usage?                 # Token使用量\n```\n\n### 3.3 日志模型\n\n```json\n{\n  \"timestamp\": \"2026-07-17T10:30:00.000Z\",\n  \"request_id\": \"abc12345\",\n  \"model\": \"gpt-4o\",\n  \"provider\": \"openai\",\n  \"request\": {\n    \"messages\": [...],\n    \"temperature\": 0.7,\n    \"max_tokens\": 4096,\n    \"stream\": true\n  },\n  \"response_status\": 200,\n  \"response_body\": {...},\n  \"latency_ms\": 1250.45,\n  \"tokens\": {\n    \"prompt\": 150,\n    \"completion\": 320,\n    \"total\": 470\n  }\n}\n```\n\n---\n\n## 4. API 设计\n\n### 4.1 端点列表\n\n| 端点 | 方法 | 描述 | 请求体 | 响应体 |\n|------|------|------|--------|--------|\n| `/v1/chat/completions` | POST | 聊天补全 | ChatCompletionRequest | ChatCompletionResponse / SSE Stream |\n| `/v1/completions` | POST | 文本补全 | CompletionRequest | CompletionResponse |\n| `/v1/models` | GET | 模型列表 | - | ModelListResponse |\n| `/health` | GET | 健康检查 | - | `{status: \"ok\"}` |\n| `/` | GET | 服务信息 | - | `{name, version, docs}` |\n\n### 4.2 请求示例\n\n**聊天补全请求**\n```bash\ncurl -X POST http://localhost:8000/v1/chat/completions \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"model\": \"gpt-4o\",\n    \"messages\": [\n      {\"role\": \"user\", \"content\": \"Hello, world!\"}\n    ],\n    \"temperature\": 0.7,\n    \"stream\": false\n  }'\n```\n\n**流式聊天请求**\n```bash\ncurl -X POST http://localhost:8000/v1/chat/completions \\\n  -H \"Content-Type: application/json\" \\\n  -d '{\n    \"model\": \"gpt-4o\",\n    \"messages\": [{\"role\": \"user\", \"content\": \"Hello!\"}],\n    \"stream\": true\n  }' \\\n  --no-buffer\n```\n\n**响应格式 (SSE)**\n```\ndata: {\"id\":\"chat-123\",\"object\":\"chat.completion.chunk\",\"choices\":[{\"delta\":{\"content\":\"Hello\"},\"finish_reason\":null}]}\n\ndata: {\"id\":\"chat-123\",\"object\":\"chat.completion.chunk\",\"choices\":[{\"delta\":{\"content\":\" there\"},\"finish_reason\":null}]}\n\ndata: [DONE]\n```\n\n---\n\n## 5. 核心流程设计\n\n### 5.1 请求转发流程\n\n```\n┌──────────────────────────────────────────────────────────────────┐\n│                        Request Forwarding                         │\n├──────────────────────────────────────────────────────────────────┤\n│                                                                  │\n│  1. 接收请求                                                     │\n│     └── FastAPI endpoint receives ChatCompletionRequest          │\n│                                                                  │\n│  2. 模型查找                                                     │\n│     └── ModelRegistry.get_model(request.model)                   │\n│                                                                  │\n│  3. 构建目标请求                                                 │\n│     ├── 添加 Authorization header                                │\n│     ├── 处理 Provider 特定转换 (e.g. Anthropic)                  │\n│     └── 设置请求 URL                                             │\n│                                                                  │\n│  4. 发送请求                                                     │\n│     ├── 非流式: client.post() -> wait response                  │\n│     └── 流式: client.stream() -> async iterate                  │\n│                                                                  │\n│  5. 记录日志                                                     │\n│     └── RequestLogger.log_request()                              │\n│                                                                  │\n│  6. 返回响应                                                     │\n│     ├── 非流式: JSONResponse                                     │\n│     └── 流式: StreamingResponse (text/event-stream)             │\n│                                                                  │\n└──────────────────────────────────────────────────────────────────┘\n```\n\n### 5.2 Anthropic 兼容处理\n\n由于 Anthropic API 与 OpenAI 格式不同，需要进行转换：\n\n```python\n# OpenAI 格式 -> Anthropic 格式转换\ndef convert_to_anthropic(openai_body: dict) -> dict:\n    \"\"\"\n    OpenAI                        Anthropic\n    ─────────────────────────────────────────\n    system message (first)   ->   system parameter\n    messages array           ->   messages array\n    max_tokens               ->   max_tokens (required)\n    temperature              ->   temperature\n    \"\"\"\n    \n    # 提取 system 消息\n    system = None\n    messages = []\n    for msg in openai_body[\"messages\"]:\n        if msg[\"role\"] == \"system\":\n            system = msg[\"content\"]\n        else:\n            messages.append(msg)\n    \n    return {\n        \"model\": openai_body[\"model\"],\n        \"messages\": messages,\n        \"max_tokens\": openai_body.get(\"max_tokens\", 4096),\n        \"system\": system,\n        \"temperature\": openai_body.get(\"temperature\"),\n    }\n```\n\n### 5.3 流式响应处理\n\n```python\nasync def forward_streaming_request(model, request_body):\n    \"\"\"\n    SSE 流式响应处理\n    \n    1. 建立 HTTP 连接，设置 stream=True\n    2. 异步迭代响应行\n    3. 解析 SSE 格式 (data: {...})\n    4. 转发给客户端\n    5. 记录完整日志\n    \"\"\"\n    async with client.stream(\"POST\", url, json=body) as response:\n        async for line in response.aiter_lines():\n            if line.startswith(\"data: \"):\n                yield f\"data: {line[6:]}\\n\\n\"\n            elif line == \"data: [DONE]\":\n                yield \"data: [DONE]\\n\\n\"\n                break\n```\n\n---\n\n## 6. 配置设计\n\n### 6.1 配置文件格式\n\n```yaml\n# config.yaml\n\nserver:\n  host: 0.0.0.0      # 监听地址\n  port: 8000         # 监听端口\n\nmodels:\n  # OpenAI 模型配置\n  gpt-4o:\n    provider: openai\n    api_key: ${OPENAI_API_KEY}        # 环境变量引用\n    base_url: https://api.openai.com/v1\n    \n  # DeepSeek 模型配置\n  deepseek-chat:\n    provider: deepseek\n    api_key: ${DEEPSEEK_API_KEY}\n    base_url: https://api.deepseek.com/v1\n    \n  # Anthropic 模型配置\n  claude-3-sonnet:\n    provider: anthropic\n    api_key: ${ANTHROPIC_API_KEY}\n    base_url: https://api.anthropic.com/v1\n\nlogging:\n  enabled: true       # 是否启用日志\n  level: INFO         # 日志级别\n  path: ./logs        # 日志目录\n  format: json        # 日志格式: json | text\n```\n\n### 6.2 环境变量支持\n\n| 变量 | 说明 | 默认值 |\n|------|------|--------|\n| `VLLM_PROXY_CONFIG` | 配置文件路径 | `config.yaml` |\n| `OPENAI_API_KEY` | OpenAI API 密钥 | - |\n| `DEEPSEEK_API_KEY` | DeepSeek API 密钥 | - |\n| `ANTHROPIC_API_KEY` | Anthropic API 密钥 | - |\n\n配置中使用 `${VAR_NAME}` 语法引用环境变量。\n\n---\n\n## 7. 日志设计\n\n### 7.1 日志存储\n\n- **位置**: `{logging.path}/requests-{YYYY-MM-DD}.jsonl`\n- **格式**: JSON Lines (每行一个 JSON 对象)\n- **编码**: UTF-8\n\n### 7.2 日志字段说明\n\n| 字段 | 类型 | 说明 |\n|------|------|------|\n| `timestamp` | string | ISO 8601 时间戳 |\n| `request_id` | string | 请求唯一标识 (8位UUID) |\n| `model` | string | 请求的模型名称 |\n| `provider` | string | 提供商标识 |\n| `request` | object | 原始请求内容 |\n| `response_status` | int | HTTP 响应状态码 |\n| `response_body` | object | 响应内容 (非流式) |\n| `latency_ms` | float | 请求耗时 (毫秒) |\n| `tokens` | object | Token 使用统计 |\n| `error` | string | 错误信息 (如果有) |\n\n### 7.3 日志示例\n\n```json\n{\"timestamp\":\"2026-07-17T10:30:00.123Z\",\"request_id\":\"a1b2c3d4\",\"model\":\"gpt-4o\",\"provider\":\"openai\",\"request\":{\"messages\":[{\"role\":\"user\",\"content\":\"Hello\"}],\"temperature\":0.7,\"stream\":false},\"response_status\":200,\"latency_ms\":1250.45,\"tokens\":{\"prompt\":10,\"completion\":5,\"total\":15}}\n```\n\n---\n\n## 8. OpenCode 集成\n\n### 8.1 OpenCode 配置\n\n在 `~/.config/opencode/opencode.json` 或项目根目录的 `opencode.json` 中配置：\n\n```json\n{\n  \"$schema\": \"https://opencode.ai/config.json\",\n  \"provider\": {\n    \"vllm-proxy\": {\n      \"npm\": \"@ai-sdk/openai-compatible\",\n      \"name\": \"vLLM Proxy\",\n      \"options\": {\n        \"baseURL\": \"http://localhost:8000/v1\"\n      },\n      \"models\": {\n        \"gpt-4o\": {\n          \"name\": \"GPT-4o (via proxy)\",\n          \"limit\": {\n            \"context\": 128000,\n            \"output\": 16384\n          }\n        },\n        \"deepseek-chat\": {\n          \"name\": \"DeepSeek Chat\",\n          \"limit\": {\n            \"context\": 64000,\n            \"output\": 8192\n          }\n        }\n      }\n    }\n  },\n  \"model\": \"vllm-proxy/gpt-4o\"\n}\n```\n\n### 8.2 请求流向\n\n```\nOpenCode                    vLLM Proxy                    Provider\n   │                            │                            │\n   │ POST /v1/chat/completions  │                            │\n   │───────────────────────────▶│                            │\n   │                            │ Lookup model config         │\n   │                            │─────────┐                  │\n   │                            │         │                  │\n   │                            │◀────────┘                  │\n   │                            │                            │\n   │                            │ Forward request             │\n   │                            │───────────────────────────▶│\n   │                            │                            │\n   │                            │ Log request                │\n   │                            │─────────┐                  │\n   │                            │         │                  │\n   │                            │◀────────┘                  │\n   │                            │                            │\n   │                            │ Response (stream)          │\n   │                            │◀───────────────────────────│\n   │                            │                            │\n   │ Response (SSE stream)      │                            │\n   │◀───────────────────────────│                            │\n   │                            │                            │\n   │                            │ Log response               │\n   │                            │─────────┐                  │\n   │                            │◀────────┘                  │\n```\n\n---\n\n## 9. 部署设计\n\n### 9.1 本地开发\n\n```bash\n# 安装依赖\npip install -r requirements.txt\n\n# 设置环境变量\nexport OPENAI_API_KEY=sk-xxx\n\n# 启动服务 (开发模式)\nuvicorn app.main:app --reload --host 0.0.0.0 --port 8000\n```\n\n### 9.2 生产部署\n\n```bash\n# 使用 gunicorn + uvicorn\npip install gunicorn\n\ngunicorn app.main:app \\\n  --workers 4 \\\n  --worker-class uvicorn.workers.UvicornWorker \\\n  --bind 0.0.0.0:8000\n```\n\n### 9.3 Docker 部署\n\n```dockerfile\nFROM python:3.11-slim\n\nWORKDIR /app\n\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\n\nCOPY app/ ./app/\nCOPY config.yaml .\n\nENV VLLM_PROXY_CONFIG=/app/config.yaml\n\nEXPOSE 8000\n\nCMD [\"uvicorn\", \"app.main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]\n```\n\n```bash\ndocker build -t vllm-proxy .\ndocker run -d \\\n  -p 8000:8000 \\\n  -e OPENAI_API_KEY=sk-xxx \\\n  -v $(pwd)/config.yaml:/app/config.yaml \\\n  vllm-proxy\n```\n\n---\n\n## 10. 扩展设计\n\n### 10.1 未来可扩展功能\n\n| 功能 | 描述 | 优先级 |\n|------|------|--------|\n| 请求修改 Hook | 在转发前修改请求内容 | 高 |\n| 响应修改 Hook | 在返回前修改响应内容 | 高 |\n| 请求限流 | 基于 IP/用户 的请求限流 | 中 |\n| 负载均衡 | 多实例负载均衡 | 中 |\n| 缓存 | 响应缓存，减少重复请求 | 中 |\n| Prometheus 指标 | 监控指标导出 | 低 |\n| Web Dashboard | 日志查看 Web 界面 | 低 |\n\n### 10.2 插件化设计 (预留)\n\n```python\n# 插件接口设计\nclass ProxyPlugin:\n    def before_request(self, request: dict) -> dict:\n        \"\"\"请求前钩子\"\"\"\n        return request\n    \n    def after_response(self, response: dict) -> dict:\n        \"\"\"响应后钩子\"\"\"\n        return response\n    \n    def on_stream_chunk(self, chunk: str) -> str:\n        \"\"\"流式数据块钩子\"\"\"\n        return chunk\n\n# 在 config.yaml 中配置\nplugins:\n  - name: request-modifier\n    enabled: true\n    config:\n      add_system_prompt: \"You are a helpful assistant.\"\n```\n\n---\n\n## 11. 错误处理\n\n### 11.1 错误响应格式\n\n```json\n{\n  \"error\": {\n    \"message\": \"Model 'unknown-model' not found\",\n    \"type\": \"NotFoundError\",\n    \"code\": \"model_not_found\"\n  }\n}\n```\n\n### 11.2 错误类型\n\n| HTTP 状态码 | 错误类型 | 说明 |\n|-------------|----------|------|\n| 400 | BadRequestError | 请求参数错误 |\n| 404 | NotFoundError | 模型不存在 |\n| 401 | AuthenticationError | API 密钥无效 |\n| 429 | RateLimitError | 请求频率超限 |\n| 500 | InternalError | 内部服务错误 |\n| 502 | BadGatewayError | 上游服务错误 |\n\n---\n\n## 12. 性能考量\n\n### 12.1 连接池管理\n\n```python\n# httpx AsyncClient 连接池配置\nclient = httpx.AsyncClient(\n    timeout=300.0,\n    limits=httpx.Limits(\n        max_keepalive_connections=20,\n        max_connections=100,\n        keepalive_expiry=30.0,\n    )\n)\n```\n\n### 12.2 内存优化\n\n- 流式响应直接透传，不缓存完整响应体\n- 日志使用追加写入，避免大内存占用\n- 使用异步 I/O，避免阻塞\n\n### 12.3 并发处理\n\n- FastAPI 原生支持异步，可处理大量并发连接\n- 每个 worker 独立进程，避免 GIL 影响\n- 推荐生产环境 4-8 workers\n\n---\n\n## 附录 A: 文件清单\n\n```\nvllm-proxy/\n├── app/\n│   ├── __init__.py          # 包初始化\n│   ├── main.py              # FastAPI 应用入口\n│   ├── config.py            # 配置加载模块\n│   ├── models.py            # 模型注册管理\n│   ├── routes/\n│   │   ├── __init__.py\n│   │   └── v1.py            # OpenAI 兼容 API 路由\n│   ├── services/\n│   │   ├── __init__.py\n│   │   ├── proxy.py         # 请求代理服务\n│   │   └── logger.py        # 日志记录服务\n│   └── schemas/\n│       ├── __init__.py\n│       └── openai.py        # Pydantic 数据模型\n├── logs/                     # 日志目录\n├── config.yaml              # 模型配置文件\n├── requirements.txt         # Python 依赖\n├── README.md                # 项目说明\n├── DESIGN.md                # 设计文档 (本文件)\n└── .gitignore               # Git 忽略配置\n```\n\n## 附录 B: API 参考\n\n详见 FastAPI 自动生成的文档：\n- Swagger UI: http://localhost:8000/docs\n- ReDoc: http://localhost:8000/redoc\n- OpenAPI JSON: http://localhost:8000/openapi.json"
}
```

**Output:**
```
Wrote file successfully.
```

---

## Assistant (Build · GLM-5 · 7.7s)

_Thinking:_

设计文档已创建完成。让我给用户一个简洁的确认。

已输出详细设计方案到 `DESIGN.md`，包含：

- 架构设计（模块职责、请求流程）
- 数据模型设计（配置、请求/响应、日志）
- API 设计（端点、示例）
- 核心流程（请求转发、Anthropic兼容、流式处理）
- 配置与日志设计
- OpenCode 集成方式
- 部署方案（本地、生产、Docker）
- 扩展设计（未来功能、插件化）
- 错误处理与性能考量

---

