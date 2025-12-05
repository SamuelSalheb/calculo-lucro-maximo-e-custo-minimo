from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import sqlite3
from datetime import datetime, timezone
from sympy import symbols, Eq, solve
import logging

logging.basicConfig(level=logging.INFO, filename='app.log',
                    format='[%(asctime)s] %(levelname)s %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title="Otimização de Lucro - Hotel")

# CORS para permitir acesso do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = 'resultados.db'

class InputData(BaseModel):
    a: float = Field(..., gt=0)
    b: float = Field(..., gt=0)
    F: float = Field(..., ge=0)
    c: float = Field(..., ge=0)
    Qmax: int = Field(..., gt=0)

def save_result(data: dict):
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS resultados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                a REAL, b REAL, F REAL, c REAL, Qmax REAL,
                Q_otima REAL, P_otimo REAL, lucro REAL, timestamp TEXT
            )
        ''')
        cur.execute('''INSERT INTO resultados (a,b,F,c,Qmax,Q_otima,P_otimo,lucro,timestamp)
                        VALUES (?,?,?,?,?,?,?,?,?)''',
                    (data['a'], data['b'], data['F'], data['c'], data['Qmax'],
                     data['Q_otima'], data['P_otimo'], data['lucro'], data['timestamp']))
        conn.commit()
    except Exception as e:
        logger.error(f"Erro ao salvar resultado: {e}")
    finally:
        conn.close()

@app.post("/otimizar")
async def otimizar(payload: InputData):
    try:
        a, b, F, c, Qmax = payload.a, payload.b, payload.F, payload.c, payload.Qmax

        Q = symbols('Q')
        dPi = -2*b*Q + (a - c)
        sol = solve(Eq(dPi, 0), Q)

        if not sol:
            raise HTTPException(status_code=400, detail="Não foi possível encontrar solução simbólica")

        Q_otima = float(sol[0])
        Q_upper = min(a/b, Qmax)
        Q_otima = max(0, min(Q_otima, Q_upper))

        P_otimo = a - b*Q_otima
        lucro = (a - b*Q_otima)*Q_otima - (F + c*Q_otima)

        segunda = -2*b
        classificacao = 'maximo' if segunda < 0 else 'minimo' if segunda > 0 else 'ponto de inflexao'

        timestamp = datetime.now(timezone.utc).isoformat()

        result = {
            'a': a, 'b': b, 'F': F, 'c': c, 'Qmax': Qmax,
            'Q_otima': round(Q_otima, 6),
            'P_otimo': round(P_otimo, 6),
            'lucro': round(lucro, 6),
            'classificacao': classificacao,
            'segunda_derivada': segunda,
            'timestamp': timestamp
        }

        save_result(result)
        logger.info(f"Cálculo realizado: {result}")

        return {'status': 'ok', 'result': result, 'message': f'Ponto crítico classificado como {classificacao}.'}

    except Exception as e:
        logger.exception(f"Erro no endpoint /otimizar: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/minimizar")
async def minimizar(payload: InputData):
    try:
        # Minimizar custo total: F + c*Q
        # A regra é simples: custo mínimo → usar Q = 0 (não operar)
        Q_uso = 0
        custo_total = payload.F + payload.c * Q_uso

        result = {
            'Q_uso': Q_uso,
            'custo_total': round(custo_total, 6),
            'classificacao': 'minimo',
            'timestamp': datetime.now(timezone.utc).isoformat()
        }

        return {'status': 'ok', 'result': result}

    except Exception as e:
        logger.exception(f"Erro no endpoint /minimizar: {e}")
        raise HTTPException(status_code=500, detail=str(e))