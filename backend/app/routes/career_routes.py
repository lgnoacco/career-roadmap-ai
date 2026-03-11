from flask import Blueprint, request, jsonify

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
   