import os 
from dotenv import load_dotenv
from crewai import Agent, Task, Crew

from crewai_tools import SerperDevTool

load_dotenv()

##tool que pesquisa na web
search_tool = SerperDevTool()

# AGENTES

researcher = Agent(
    role="Senior Researcher Analyst",
    goal="Pesquisar somente notícias em tempo real e apresentar apenas as 5 notícias mais populares do dia, não apresentar nenhuma notícia anterior a data do qual você estiver procurando",
    backstory="Você tem capacidade de fazer pesquisas web em tempo real. E você deve apresentar somente notícias que surgiram no dia que você está procurando e nenhuma outra data anterior",
    verbose=True,
    allow_delegation=False,
    tools=[search_tool],
)

analyst = Agent(
    role="Tech Content Strategist",
    goal="Craft compelling content on tech advancements",
    backstory="Você é um analista estrategista de marketing renomado e tem a capacidade de identificar tendências emergentes e criar conteúdo envolvente sobre avanços tecnológicos.",
    verbose=True,
    allow_delegation=False,
)

# TAREFAS

task1 = Task(
    description="Pesquisar as 5 notícias mais populares do dia sobre tecnologia. E me apresente 5 resultados relevantes e atuais sobre tecnologia me fornecendo a URL de cada uma das notícias incluindo o título, não apresente nenhuma notícia anterior a data do qual você estiver procurando",
    expected_output="5 notícias mais populares do dia sobre tecnologia, incluindo o título e a URL de cada notícia.",
    agent=researcher
)

task2 = Task(
    description="Usando a resposta o Agente anterior, você vai selecionar apenas 1 das notícias e me fornecer a url dela, junto com o título. A notícia deve ser a mais relevante e atual possível, e deve ser uma notícia que seja sobre um avanço tecnológico e que deve despertar curiosidade e trazer engajamento.",
    expected_output="Resposta curta, contendo somente a url da notícia em si e um título",
    agent=analyst
)

# PROCESSO

processo = Crew(
    agents=[researcher, analyst],
    tasks=[task1, task2],
    verbose=True,
)

result = processo.kickoff()
print("####################################")
print(result)