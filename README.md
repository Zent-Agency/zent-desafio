# Desafío técnico Zent

## El escenario

Un cliente de Zent vende artículos de oficina y hogar. Quiere que sus compradores puedan consultar sus pedidos y dejar reclamos hablando con un agente, sin llamar por teléfono.

El cliente tiene un sistema viejo con una base MySQL. Zent ya armó una API que se conecta a esa base y a una base propia, y que resuelve dos cosas: vincular a un comprador con su cliente y consultar el estado de un pedido.

## Qué te pedimos

Construí un **agente conversacional** usando el modelo de lenguaje que prefieras. Si no tenés uno, hay proveedores con plan gratuito: elegí uno y contanos por qué en tu README.

Un comprador tiene que poder:

1. **Vincularse** con su código de vinculación.
2. **Consultar el estado** de un pedido.
3. **Ver el detalle** de un pedido: qué productos tiene, cantidades y precios.
4. **Listar sus pedidos.**
5. **Dejar un reclamo** sobre un pedido.

Las dos primeras ya existen en la API. Para las otras tres vas a tener que agregar endpoints. Podés modificar la API y el resto del repo como te parezca.

Para probar, tu cliente es **Martín Peña** y su código de vinculación es **`RH548BKFM968`**.

Podés (y te recomendamos) usar IA para programar. Estimamos **2 a 3 horas** de trabajo y tenés **una semana** para entregar. Si algo no está claro, preguntanos respondiendo el mail.

## Qué entregar

1. Creá tu copia del repo con **Use this template → Create a new repository**, en tu cuenta de GitHub y como **privado**.
2. Invitá a `hernei152` como colaborador (Settings → Collaborators → Add people).
3. Trabajá en una rama nueva (por ejemplo `entrega`) y, cuando termines, **abrí un pull request contra `main`** en tu repo.

El PR tiene que incluir:

- **Tu código**, con el historial de commits.
- **El transcript completo de tu sesión con la IA** (exportado o copiado, en el formato que te quede cómodo).
- **Un README** con cómo correr tu agente y las decisiones y supuestos que tomaste.

Después hacemos una charla de 30 minutos sobre lo que entregaste.

## Qué hay en el repo

Tres servicios con Docker:

- **legacy-db**: MySQL 5.7 del cliente, base `ventas`, con sus clientes y pedidos.
- **zent-db**: Postgres 16 de Zent, donde guardamos qué sesión está vinculada a qué cliente.
- **api**: API en FastAPI (Python 3.12) que lee de las dos bases.

## Cómo levantarlo

```bash
docker compose up --build
```

La API queda en `http://localhost:8000` (docs interactivas en `http://localhost:8000/docs`).

## Endpoints

Al vincular, la API devuelve un `session_id`. Los endpoints que necesitan saber quién pregunta lo reciben en el header `X-Session-Id`.

**`GET /health`**

```bash
curl http://localhost:8000/health
```

**`POST /vinculaciones`**: crea una sesión vinculada a un cliente a partir de su código de vinculación.

```bash
curl -X POST http://localhost:8000/vinculaciones \
  -H "Content-Type: application/json" \
  -d '{"codigo": "RH548BKFM968"}'
```

```json
{"cliente": "Martín Peña", "session_id": "q3Zx...Lw"}
```

**`GET /pedidos/{nro}`**: devuelve número, fecha y estado de un pedido. La sesión tiene que estar vinculada.

```bash
curl http://localhost:8000/pedidos/12369 -H "X-Session-Id: <session_id>"
```

## Conectarse a las bases

MySQL (usuario de solo lectura):

```bash
docker compose exec legacy-db mysql -uzent_ro -pzent_ro_2024 ventas
```

O desde tu máquina: `localhost:3306`, usuario `zent_ro`, clave `zent_ro_2024`, base `ventas`.

Postgres:

```bash
docker compose exec zent-db psql -U zent zent
```

O desde tu máquina: `localhost:5432`, usuario `zent`, clave `zent`, base `zent`.

## Tests

Con el compose levantado:

```bash
docker compose exec api pytest
```
