from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from capital_api import get_account_info, place_order
from strategy import analyze_candles
import pandas as pd
from models import db, Trade

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///trades.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/account", methods=["GET"])
def account():
    return jsonify(get_account_info())

@app.route("/signal", methods=["POST"])
def signal():
    data = request.json
    candles = pd.DataFrame(data['candles'])
    signals = analyze_candles(candles)
    return jsonify({"signals": signals})

@app.route("/trade", methods=["POST"])
def trade():
    data = request.json
    symbol = data.get("symbol", "EURUSD")
    direction = data.get("direction")
    size = data.get("size", 100)
    order = place_order(symbol, direction, size)
    if order.get("id"):
        trade = Trade(symbol=symbol, direction=direction, price=order.get("price", 0), status="OPEN")
        db.session.add(trade)
        db.session.commit()
    return jsonify(order)

@app.route("/trades", methods=["GET"])
def trades():
    all_trades = Trade.query.all()
    return jsonify([{
        "id": t.id,
        "symbol": t.symbol,
        "direction": t.direction,
        "price": t.price,
        "status": t.status,
        "timestamp": t.timestamp
    } for t in all_trades])

if __name__ == "__main__":
    app.run(debug=True)