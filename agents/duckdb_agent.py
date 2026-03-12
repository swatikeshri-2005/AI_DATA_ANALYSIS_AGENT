import duckdb # type: ignore

from openai import OpenAI # type: ignore

from config.settings import OPENAI_API_KEY, MODEL_NAME


class DuckDBAgent:

    def __init__(self):

        self.conn = duckdb.connect()

        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def load_dataframe(self, df):

        self.conn.register("data", df)

    def generate_sql(self, question):
        prompt = f"""
        You are a data analyst.

        Convert the following question into SQL.

        Table name: data

        Question:
        {question}

        Return only SQL query.
        """

        response = self.client.chat.completions.create(

            model=MODEL_NAME,

            messages=[
                {"role": "user", "content": prompt}
            ]

        )
        sql = response.choices[0].message.content

        return sql

    
    def run_query(self, sql):

        result = self.conn.execute(sql).fetchdf()

        return result