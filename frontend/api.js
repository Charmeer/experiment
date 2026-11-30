export async function fetchUsers() {
  const res = await fetch("/users");
  if (!res.ok) {
    throw new Error(`Failed to fetch users: ${res.status}`);
  }
  return res.json();
}
