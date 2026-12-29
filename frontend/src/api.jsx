const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

function errorMessage(body){
    if( typeof body?.detail === "string") return body.detail;
    if (Array.isArray(body?.detail)) {
    return body.detail.map((e) => `${e.loc.at(-1)}: ${e.msg}`).join(". ");
  }
  return "Something went wrong on the server."
}

async function request(path, options){
    let response;
    try{
        response = await fetch(`${API_URL}${path}`, options);
    }
    catch{
        throw new Error("Cannot connect to the server. Please check your internet connection or try again later.");
    }
    if(!response.ok){
        throw new Error(errorMessage(await response.json().catch(()=>null)));
    }
    return response.status === 204?null:response.json();
}

export const createAnalysis = (formFata) =>
    request("/analyses", {
        method: "POST",
        body: formFata,
    });