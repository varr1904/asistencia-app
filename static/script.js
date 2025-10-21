document.getElementById('formRegistro').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);
    await fetch('/registrar', { method: 'POST', body: formData });
    location.reload();
});

async function marcarAsistencia(id, taller) {
    await fetch('/asistencia', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id, taller })
    });
}
