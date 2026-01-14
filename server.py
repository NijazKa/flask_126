from flask import Flask, jsonify, request
from flask.views import MethodView
from flask_bcrypt import Bcrypt
from sqlalchemy.exc import IntegrityError

from db import Session, Market
#from errors import HttpError
#from schema import CreateUser, UpdateUser, validate

class MarketView(MethodView):
    def get(self, ticket_id: int):
        with Session() as session:
            ticket = session.get(Market, ticket_id)
            if ticket is None:
                http_response = jsonify({"error": "user not found"})
                http_response.status_code = 404
                return http_response
            return jsonify(ticket.dict)

    def post(self):
        json_data = request.json
        with Session() as session:
            ticket = Market(title=json_data["title"], description=json_data["description"], owner=json_data['owner'])
            session.add(ticket)
            try:
                session.commit()
            except IntegrityError:
                http_response = jsonify({"error": "ticket with this title already exists"})
                http_response.status_code = 409
                return http_response
            return jsonify(ticket.id_dict)
        pass

    def delete(self, ticket_id: int):
        with Session() as session:
            ticket = session.get(Market, ticket_id)
            if ticket is None:
                http_response = jsonify({"error": "title not found"})
                http_response.status_code = 404
                return http_response
            session.delete(ticket)
            session.commit()
            return jsonify({"title": "deleted"})




app = Flask("app")


ticket_view = MarketView.as_view("market_view")

app.add_url_rule('/markets/<int:ticket_id>', view_func=ticket_view, methods=["GET", "DELETE"])
app.add_url_rule('/markets/', view_func=ticket_view, methods=["POST"])
app.run()