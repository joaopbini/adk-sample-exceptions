# **Project Name**

Um projeto Python que se integra com a **Google Vertex AI** usando o **Agent Development Kit** (ADK). 🤖

---

## **Requisitos**

- Python 3.11+
- pip

---

## **Configuração**

Para começar, siga estes passos para configurar o projeto:

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/joaopbini/adk-sample-exceptions.git
    cd adk-sample-exceptions
    ```

2.  **Crie e ative o ambiente virtual (.venv):**

    Criar um ambiente virtual isola as dependências do projeto das dependências globais do seu sistema, o que é uma prática recomendada.

    * **No Linux / macOS:**

        ```bash
        python3 -m venv .venv
        source .venv/bin/activate
        ```

    * **No Windows:**

        ```bash
        python -m venv .venv
        .venv\Scripts\activate
        ```

3.  **Instale as dependências:**

    Com o ambiente virtual ativado, instale as bibliotecas necessárias listadas em `requirements.txt`.

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure as variáveis de ambiente:**

    Crie um arquivo chamado **`.env`** na raiz do projeto e adicione suas credenciais e configurações. Substitua `<your-project-id>` e `<your-location>` pelas informações do seu projeto na Google Cloud.

    ```dotenv
    GOOGLE_GENAI_USE_VERTEXAI=1
    GOOGLE_CLOUD_PROJECT=<your-project-id>
    GOOGLE_CLOUD_LOCATION=<your-location>
    ```

---

## **Uso**

Para executar o projeto, certifique-se de que o ambiente virtual está ativado e execute o script principal.

```bash
python runner.py