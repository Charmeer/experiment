export async function ping() {
  const res = await fetch("/ping");
  return res.json();
}
