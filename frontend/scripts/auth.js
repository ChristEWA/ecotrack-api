// minimal auth helper
export async function login(email, password) {
  const res = await fetch("/api/v1/auth/login", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({email,password})});
  if (!res.ok) throw new Error("Login failed");
  return res.json();
}
