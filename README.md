 HEAD
\# GeminiCapstone – SSB Agentic AI Project



\*\*Description:\*\*

GeminiCapstone is an AI-powered SSB interview preparation tool. It leverages Google Generative AI (Gemini) to simulate interview questions, provide feedback, and analyze candidate performance in an agentic, dynamic manner — without relying on static question pools. The system focuses on current affairs, personality, leadership, and situational awareness, giving realistic, brutally honest evaluations.



---



\## Features



\* \*\*Dynamic Question Generation:\*\* Generates questions using AI and current news topics while keeping current affairs <50% of total questions.

\* \*\*Agentic Feedback:\*\* AI-driven feedback on candidate answers with focus on relevance, depth, seriousness, and personality traits.

\* \*\*Follow-Up Questions:\*\* Probes deeper into answers to assess critical thinking and leadership qualities.

\* \*\*Performance Analysis:\*\* AI-assisted summary of session performance with strengths, weaknesses, and improvement recommendations.

\* \*\*Session Recording:\*\* Saves candidate sessions and feedback for review and tracking.

\* \*\*Fallback Mechanisms:\*\* Ensures meaningful questions and feedback even if AI fails.



---



\## Project Structure



```

geminiproject/

│

├── agent/                        # Core AI agents

│   ├── main\_agent.py

│   ├── question\_agent.py

│   ├── answer\_agent.py

│   ├── feedback\_agent.py

│   ├── performance\_agent.py

│   └── session\_recorder.py

│

├── tools/                        # Utility modules

│   ├── file\_manager.py

│   └── performance\_analyzer.py

│

├── .env                          # API keys (not committed)

├── requirements.txt              # Python dependencies

└── main.py                       # Entry point to run the project

```



---



\## Setup Instructions



1\. Clone the repository:



&nbsp;  ```bash

&nbsp;  git clone https://github.com/your-username/GeminiCapstone.git

&nbsp;  cd GeminiCapstone

&nbsp;  ```



2\. Install dependencies:



&nbsp;  ```bash

&nbsp;  pip install -r requirements.txt

&nbsp;  ```



3\. Add your API keys in a `.env` file:



&nbsp;  ```

&nbsp;  GEN\_API\_KEY=your\_google\_generative\_ai\_key

&nbsp;  NEWSAPI\_KEY=your\_newsapi\_key

&nbsp;  GEN\_MODEL=gemini-1.5-flash

&nbsp;  ```



&nbsp;  ⚠ \*\*Do not commit your `.env` file to GitHub.\*\*



4\. Run the project:



&nbsp;  ```bash

&nbsp;  python main.py

&nbsp;  ```



---



\## Usage



\* Answer dynamically generated SSB-style questions.

\* Receive AI feedback instantly.

\* Track your performance and improvements over sessions.

\* Explore follow-up questions for deeper practice.



---



\## Notes



\* Current affairs questions are limited to <50% of the session.

\* Remaining questions assess personality, leadership, decision-making, and self-awareness.

\* If AI generation fails, fallback questions and simple feedback ensure continuity.



---



\## Author



Swaraj Chavan



---



This project is part of Kaggle Capstone Portfolio and designed for Agentic AI multi agent practice.




# SSB-AI-INTERVIEW
“AI-driven SSB interview simulator with dynamic question generation, feedback, and performance analysis.”
 6862ac1deb98d50a0a467d5b6aff8aafc46b86b6
