import os
import random
import requests
import google.generativeai as genai


class DynamicQuestionAgent:
    def __init__(self):
        self.history = []

        # Load .env
        self.news_api_key = os.getenv("NEWSAPI_KEY")
        self.gen_api_key = os.getenv("GEN_API_KEY")
        self.model_name = os.getenv("GEN_MODEL", "gemini-1.5-flash")

        if self.gen_api_key:
            genai.configure(api_key=self.gen_api_key)

        # ------------------------------
        #  QUESTION POOLS
        # ------------------------------

        # 1) CURRENT AFFAIRS (max 50%)
        self.ca_pool = [
            "What is your opinion on the recent economic reforms in India?",
            "How do you see India’s defence modernisation efforts?",
            "What is your view on Artificial Intelligence policies in 2025?",
            "How do global conflicts affect India strategically?",
            "What are the implications of climate change on national security?",
        ]

        # 2) PERSONALITY / BEHAVIOUR (SSB-style)
        self.personal_pool = [
            "Tell me three qualities you are proud of and one you want to improve.",
            "What is one major failure in your life and what did you learn from it?",
            "Describe a stressful situation you handled recently.",
            "What habits define your discipline level?",
            "If we ask your parents what your weakness is, what would they say?",
            "What motivates you to join the Armed Forces?",
            "Describe an incident where you took leadership without being told.",
            "What is the biggest risk you have taken in life?",
        ]

        # 3) GENERAL INTROSPECTION / SITUATION
        self.situation_pool = [
            "If given command of a team of 10 people, how would you lead them?",
            "Suppose your friend cheats in an exam, what will you do?",
            "You are failing repeatedly in a goal. Will you continue or switch paths?",
            "What does ‘responsibility’ mean to you?",
        ]


    # ---------------------------------------------------
    # FETCH CURRENT NEWS USING NEWSAPI (Level 1 source)
    # ---------------------------------------------------
    def pull_latest_news_topic(self):
        try:
            if not self.news_api_key:
                return None
            url = (
                f"https://newsapi.org/v2/top-headlines?country=in&apiKey={self.news_api_key}"
            )
            res = requests.get(url).json()
            articles = res.get("articles", [])
            if not articles:
                return None

            random.shuffle(articles)
            for a in articles:
                if a.get("title"):
                    return a["title"]

            return None
        except:
            return None


    # ---------------------------------------------------
    # GENERATE WITH GEMINI (Level 2 source)
    # ---------------------------------------------------
    def generate_genai_question(self):
        try:
            model = genai.GenerativeModel(self.model_name)
            prompt = (
                "Generate one SSB Interview-style question. It should be serious and "
                "focused on personality, leadership, decision making or self-awareness. "
                "Return ONLY the question."
            )
            out = model.generate_content(prompt)
            return out.text.strip() if out and out.text else None
        except Exception as e:
            print(f"[WARN] Gemini generation failed: {e}")
            return None


    # ---------------------------------------------------
    # HYBRID FINAL QUESTION MAKER
    # ---------------------------------------------------
    def get_question(self):

        # 1) 50% probability → CA type
        is_ca = random.random() < 0.50

        # ----------------------------------
        # CASE A — CURRENT AFFAIRS
        # ----------------------------------
        if is_ca:

            # Level 1 → Fresh Topic from NewsAPI
            topic = self.pull_latest_news_topic()
            if topic:
                q = f"What is your opinion on the recent developments related to '{topic}'?"
                if q not in self.history:
                    self.history.append(q)
                    return q

            # Level 2 → fallback to CA pool
            if self.ca_pool:
                q = random.choice(self.ca_pool)
                if q not in self.history:
                    self.history.append(q)
                    return q

        # ----------------------------------
        # CASE B — NON CURRENT AFFAIRS
        # 1) Try Gemini
        # ----------------------------------
        gen_q = self.generate_genai_question()
        if gen_q and gen_q not in self.history:
            self.history.append(gen_q)
            return gen_q

        # ----------------------------------
        # CASE C — Fallback to PERSONALITY POOL
        # ----------------------------------
        if self.personal_pool:
            q = random.choice(self.personal_pool)
            if q not in self.history:
                self.history.append(q)
                return q

        # ----------------------------------
        # CASE D — Final backup (Situation)
        # ----------------------------------
        q = random.choice(self.situation_pool)
        self.history.append(q)
        return q
