from flask import Flask, request, jsonify
from config import Config
from service.argyle import getToken,getPaystubs
from collections import defaultdict
from decimal import Decimal
app = Flask(__name__)
app.config.from_object(Config)


@app.route('/argyle/link-token', methods=['POST'])
def get_token_route():
    data = request.get_json()
    if not data or 'id' not in data:
        return jsonify({'error': 'Missing id in request body'}), 400

    id_value = data['id']
    result = getToken(id_value)
    return jsonify(result)

@app.route('/argyle/user-income', methods=['GET'])
def get_summary_route():
    user_id = request.args.get("id")
    year = int(request.args.get("year"))
    month = int(request.args.get("month"))

    if not user_id:
        return jsonify({"error": "Missing 'id' parameter"}), 400
    
    if not month:
        return jsonify({"error": "Missing 'month' parameter"}), 400

    full_data = getPaystubs(user_id,year,month)

    if "results" not in full_data:
        return {'error': 'Invalid response structure'}

    summary = defaultdict(lambda: {"gross_pay": Decimal("0.00"), "net_pay": Decimal("0.00")})

    for item in full_data["results"]:
        employer = item.get("employer")
        if not employer:
            continue

        gross = Decimal(item.get("gross_pay", "0.00"))
        net = Decimal(item.get("net_pay", "0.00"))

        summary[employer]["gross_pay"] += gross
        summary[employer]["net_pay"] += net

    total_net = sum(data["net_pay"] for data in summary.values())

    result = {
        "total_net_pay": float(total_net),
        "by_employer": {
            emp: {
                "gross_pay": float(data["gross_pay"]),
                "net_pay": float(data["net_pay"]),
                "net_pay_percentage": round(float(data["net_pay"] / total_net * 100), 2) if total_net > 0 else 0.0
            }
            for emp, data in summary.items()
        }
    }

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
