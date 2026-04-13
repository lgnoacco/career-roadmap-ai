from flask import Blueprint, request, jsonify

from backend.app.services import roadmap_service

roadmap_route = Blueprint ('roadmap_routes'), __name__

@roadmap_route.route("/api/roadmap", methods=["POST"])

def generate_roadmap():
    data = request.get_json()
    career = data.get("career")

    roadmap_routes = {
       #adicionar cursos para API 

    }

    return jsonify({
"career" : career,
"roadmap" : roadmap

   
   } )        
   