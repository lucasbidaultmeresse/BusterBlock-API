from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt
import requests
import os

# --- Variables d'environnement ---
AUTH0_DOMAIN = os.getenv("AUTH0_DOMAIN")
AUTH0_AUDIENCE = os.getenv("AUTH0_AUDIENCE")
ALGORITHMS = ["RS256"]

bearer_scheme = HTTPBearer()

# --- Cache JWKS ---
JWKS_CACHE = None


# ---------------------------------------------------------------------------
# Récupération et mise en cache des clés JWKS
# ---------------------------------------------------------------------------
def obtenir_cle_jwks():
    global JWKS_CACHE
    if JWKS_CACHE is None:
        url = f"https://{AUTH0_DOMAIN}/.well-known/jwks.json"
        réponse = requests.get(url)
        if réponse.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Impossible de récupérer les clés JWKS"
            )
        JWKS_CACHE = réponse.json()
    return JWKS_CACHE


# ---------------------------------------------------------------------------
# Décodage du jeton JWT + extraction des rôles
# ---------------------------------------------------------------------------
def decoder_jeton(jeton: str):
    jwks = obtenir_cle_jwks()
    en_tete = jwt.get_unverified_header(jeton)

    rsa_key = {}
    for key in jwks["keys"]:
        if key["kid"] == en_tete["kid"]:
            rsa_key = {
                "kty": key["kty"],
                "kid": key["kid"],
                "use": key["use"],
                "n": key["n"],
                "e": key["e"],
            }
            break

    if not rsa_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Clé JWKS introuvable"
        )

    try:
        payload = jwt.decode(
            jeton,
            rsa_key,
            algorithms=ALGORITHMS,
            audience=AUTH0_AUDIENCE,
            issuer=f"https://{AUTH0_DOMAIN}/"
        )

        # -------------------------------------------------------------------
        # Extraction des rôles
        # Auth0 insère les rôles dans un claim personnalisé avec un namespace
        # ex :  "https://monapi.com/roles": ["admin", "gestionnaire"]
        # -------------------------------------------------------------------

        # Claim dynamique basé sur l'audience
        namespace_roles = f"{AUTH0_AUDIENCE}/roles"

        roles = (
            payload.get(namespace_roles) or
            payload.get("roles") or
            payload.get("permissions") or
            []
        )

        # Normaliser en liste
        if not isinstance(roles, list):
            roles = [roles]

        # Ajouter les rôles normalisés dans le payload
        payload["roles"] = roles

        return payload

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Jeton expiré"
        )
    except jwt.JWTClaimsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Claims du jeton invalides"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Jeton invalide ({str(e)})"
        )


# ---------------------------------------------------------------------------
# Exiger un jeton valide
# ---------------------------------------------------------------------------
def exiger_jeton(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    jeton = credentials.credentials
    return decoder_jeton(jeton)


# ---------------------------------------------------------------------------
# Exiger un rôle particulier (ex: admin)
# ---------------------------------------------------------------------------
def exiger_role(role: str):

    def decorateur(utilisateur = Depends(exiger_jeton)):
        roles = utilisateur.get("roles", [])

        if role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Accès interdit - Rôle '{role}' requis"
            )

        return utilisateur  # Permet d'afficher le rôle et le nom dans la route

    return decorateur
