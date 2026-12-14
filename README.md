# Muft Ilaj – build tools

Is branch (`tools`) mein website banane wale scripts hain. Live website `main` branch mein hai,
aur Hostinger sirf `main` ko deploy karta hai, is liye yeh scripts public nahi hote.

- `build.py` – site/ folder aur Hostinger zip banata hai. Domain badalna ho to sirf `BASE_URL` badlein.
- `maps/` – hospital pages par Google Map lagane ka script aur data.
- `photos/` – hospital photos ka script aur picks list (original photos repo mein nahi).
- `hostinger-upload-guide.md` – purana zip upload tareeqa.

Har nayi build ke baad: `site/` ka sara content `main` branch ki root par copy karein, commit karein, push karein.
Hostinger auto-deploy khud live site update kar dega.
