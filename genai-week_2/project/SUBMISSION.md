# Week 2 Submission

## What I Built

For Week 2, I built a research assistant that combines tool calling, an agent loop, web search, webpage fetching, and a terminal user interface. The project is based on the idea that the language model can request tools when it needs additional information instead of answering immediately.

I first completed the three build exercises. Build 1 helped me understand how tool calling works internally by manually parsing tool calls and dispatching them to Python functions. Build 2 introduced the OpenAI SDK tool-calling workflow, where the model can automatically request tools through tool schemas. Build 3 focused on building a Textual-based terminal interface that allows users to interact with the chatbot in a full-screen application.

The final project combines these ideas into a research agent. The agent can search the web using Serper, fetch webpage content using Requests and Trafilatura, and generate answers using OpenRouter. The application is designed to work through a terminal interface built with Textual.

## How the Agent Loop Works

The agent loop begins when the user submits a research question. The question is sent to the language model together with the available tool definitions. If the model determines that it needs external information, it generates a tool call instead of a final answer.

The application detects the requested tool, executes the corresponding Python function, and returns the result back to the model. The model can then decide whether more information is needed or whether it has enough context to answer the question.

This process continues until the model generates a final response. To prevent infinite loops, I added a maximum iteration limit so the agent cannot continue requesting tools indefinitely.

## Design Decision

One design decision I made was to limit the amount of webpage content returned by the web fetching tool. Many webpages contain large amounts of text that are not always relevant to the user's question. Returning the entire page would increase token usage and slow down the application.

To address this, I truncated the extracted content before sending it back to the model. This kept the context manageable while still providing enough information for the model to generate useful answers. I also separated the project into multiple files such as `tools.py`, `agent.py`, and `tui.py` to make the code easier to organize and debug.

## Challenges and Surprises

The most challenging part of the assignment was working with the Textual framework. Since I had not built a terminal user interface before, it took some time to understand widgets, event handling, and keyboard shortcuts. I also encountered issues related to package installation and project structure while connecting the different components together.

One thing that surprised me was how much work is hidden behind tool calling. Before completing Build 1, I thought the model automatically knew how to execute functions. After manually implementing parsing, dispatching, and tool responses, I gained a much better understanding of what the SDK is doing behind the scenes.

## Future Improvements

Given more time, I would improve the user interface by adding response streaming so answers appear gradually rather than all at once. I would also add a second panel showing tool calls and tool results in real time, making it easier to understand how the agent is reasoning.

Another improvement would be stronger error handling for failed searches, unavailable webpages, and network issues. Finally, I would like to expand the research capabilities by integrating more academic paper sources and improving long-term conversation memory so the agent can maintain context across longer sessions.

Overall, this assignment helped me understand how modern AI agents work internally. The combination of tool calling, agent loops, and terminal interfaces provided practical experience beyond a standard chatbot and gave me a better understanding of how systems such as Perplexity and other research assistants are built.
