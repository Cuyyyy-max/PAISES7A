const tablaPaises = document.querySelector("#tabla-paises");
const tablaProvincias = document.querySelector("#tabla-provincias");
const textoPaisSeleccionado = document.querySelector("#pais-seleccionado");
const botonNuevaProvincia = document.querySelector("#boton-nueva-provincia");
const formularioPais = document.querySelector("#formulario-pais");
const formularioProvincia = document.querySelector("#formulario-provincia");
const modalPais = bootstrap.Modal.getOrCreateInstance(document.querySelector("#modal-pais"));
const modalProvincia = bootstrap.Modal.getOrCreateInstance(document.querySelector("#modal-provincia"));

let paises = [];
let paisActivoId = null;
let paisEditandoId = null;
let provinciaEditandoId = null;

async function solicitar(url, opciones = {}) {
  const respuesta = await fetch(url, {
    ...opciones,
    headers: {
      "Content-Type": "application/json",
      ...(opciones.headers || {})
    }
  });
  if (respuesta.status === 204) return null;
  const datos = await respuesta.json();
  if (!respuesta.ok) throw new Error(datos.error || "No se pudo completar la operacion.");
  return datos;
}

function mostrarMensaje(texto, tipo = "success") {
  const contenedor = document.querySelector("#mensajes");
  contenedor.innerHTML = "";
  const alerta = document.createElement("div");
  alerta.className = `alert alert-${tipo} alert-dismissible fade show`;
  alerta.setAttribute("role", "alert");
  alerta.textContent = texto;
  const cerrar = document.createElement("button");
  cerrar.type = "button";
  cerrar.className = "btn-close";
  cerrar.setAttribute("data-bs-dismiss", "alert");
  cerrar.setAttribute("aria-label", "Cerrar");
  alerta.append(cerrar);
  contenedor.append(alerta);
}

function escapar(texto) {
  return String(texto).replace(/[&<>"']/g, (caracter) => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#039;"
  })[caracter]);
}

async function cargarPaises() {
  paises = await solicitar("/api/paises");
  if (paisActivoId && !paises.some((pais) => pais.pais_id === paisActivoId)) {
    paisActivoId = null;
  }
  tablaPaises.innerHTML = "";

  if (paises.length === 0) {
    tablaPaises.innerHTML = '<tr><td colspan="3" class="text-center text-secondary py-4">No hay paises registrados.</td></tr>';
  }

  for (const pais of paises) {
    const fila = document.createElement("tr");
    if (pais.pais_id === paisActivoId) fila.classList.add("fila-seleccionada");
    fila.innerHTML = `
      <td>${pais.pais_id}</td>
      <td class="fw-medium">${escapar(pais.pais_descripcion)}</td>
      <td><div class="acciones">
        <button class="btn btn-sm btn-outline-primary" data-accion="ver" data-id="${pais.pais_id}">Ver provincias</button>
        <button class="btn btn-sm btn-outline-secondary" data-accion="editar" data-id="${pais.pais_id}">Editar</button>
        <button class="btn btn-sm btn-outline-danger" data-accion="eliminar" data-id="${pais.pais_id}">Eliminar</button>
      </div></td>`;
    tablaPaises.append(fila);
  }

  const selector = document.querySelector("#pais-provincia");
  const valorAnterior = selector.value;
  selector.innerHTML = '<option value="">Selecciona un pais</option>';
  for (const pais of paises) {
    const opcion = document.createElement("option");
    opcion.value = pais.pais_id;
    opcion.textContent = pais.pais_descripcion;
    selector.append(opcion);
  }
  if (valorAnterior && paises.some((pais) => String(pais.pais_id) === valorAnterior)) {
    selector.value = valorAnterior;
  }
  actualizarPaisActivo();
}

function actualizarPaisActivo() {
  const pais = paises.find((elemento) => elemento.pais_id === paisActivoId);
  textoPaisSeleccionado.textContent = pais
    ? `Pais seleccionado: ${pais.pais_descripcion}`
    : "Selecciona un pais en la tabla superior.";
  botonNuevaProvincia.disabled = !pais;
  if (!pais) {
    tablaProvincias.innerHTML = '<tr><td colspan="4" class="text-center text-secondary py-4">Selecciona un pais para cargar sus provincias.</td></tr>';
  }
}

async function seleccionarPais(paisId) {
  paisActivoId = Number(paisId);
  await cargarPaises();
  const provincias = await solicitar(`/api/paises/${paisActivoId}/provincias`);
  tablaProvincias.innerHTML = "";
  if (provincias.length === 0) {
    tablaProvincias.innerHTML = '<tr><td colspan="4" class="text-center text-secondary py-4">Este pais aun no tiene provincias.</td></tr>';
    return;
  }
  for (const provincia of provincias) {
    const fila = document.createElement("tr");
    fila.innerHTML = `
      <td>${provincia.pro_id}</td>
      <td class="fw-medium">${escapar(provincia.pro_descripcion)}</td>
      <td>${escapar(provincia.pais_descripcion)}</td>
      <td><div class="acciones">
        <button class="btn btn-sm btn-outline-secondary" data-accion="editar" data-id="${provincia.pro_id}">Editar</button>
        <button class="btn btn-sm btn-outline-danger" data-accion="eliminar" data-id="${provincia.pro_id}">Eliminar</button>
      </div></td>`;
    tablaProvincias.append(fila);
  }
}

document.querySelector("#boton-nuevo-pais").addEventListener("click", () => {
  paisEditandoId = null;
  formularioPais.reset();
  document.querySelector("#titulo-modal-pais").textContent = "Agregar pais";
  modalPais.show();
});

document.querySelector("#boton-nueva-provincia").addEventListener("click", () => {
  provinciaEditandoId = null;
  formularioProvincia.reset();
  document.querySelector("#titulo-modal-provincia").textContent = "Agregar provincia";
  document.querySelector("#pais-provincia").value = String(paisActivoId);
  modalProvincia.show();
});

tablaPaises.addEventListener("click", async (evento) => {
  const boton = evento.target.closest("[data-accion]");
  if (!boton) return;
  const id = Number(boton.dataset.id);
  const pais = paises.find((elemento) => elemento.pais_id === id);
  if (boton.dataset.accion === "ver") {
    try {
      await seleccionarPais(id);
      document.querySelector("#provincias").scrollIntoView({ behavior: "smooth" });
    } catch (error) {
      mostrarMensaje(error.message, "danger");
    }
  } else if (boton.dataset.accion === "editar") {
    paisEditandoId = id;
    document.querySelector("#descripcion-pais").value = pais.pais_descripcion;
    document.querySelector("#titulo-modal-pais").textContent = "Editar pais";
    modalPais.show();
  } else if (boton.dataset.accion === "eliminar") {
    if (!confirm(`¿Eliminar el pais ${pais.pais_descripcion}? Esta accion no se puede deshacer.`)) return;
    try {
      await solicitar(`/api/paises/${id}`, { method: "DELETE" });
      mostrarMensaje("Pais eliminado correctamente.");
      await cargarPaises();
    } catch (error) {
      mostrarMensaje(error.message, "danger");
    }
  }
});

formularioPais.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  if (!formularioPais.reportValidity()) return;
  const descripcion = document.querySelector("#descripcion-pais").value;
  try {
    await solicitar(paisEditandoId ? `/api/paises/${paisEditandoId}` : "/api/paises", {
      method: paisEditandoId ? "PUT" : "POST",
      body: JSON.stringify({ descripcion })
    });
    modalPais.hide();
    mostrarMensaje(paisEditandoId ? "Pais actualizado correctamente." : "Pais creado correctamente.");
    await cargarPaises();
    if (paisActivoId) await seleccionarPais(paisActivoId);
  } catch (error) {
    mostrarMensaje(error.message, "danger");
  }
});

tablaProvincias.addEventListener("click", async (evento) => {
  const boton = evento.target.closest("[data-accion]");
  if (!boton) return;
  const id = Number(boton.dataset.id);
  if (boton.dataset.accion === "editar") {
    try {
      const provincia = await solicitar(`/api/provincias/${id}`);
      provinciaEditandoId = id;
      document.querySelector("#descripcion-provincia").value = provincia.pro_descripcion;
      document.querySelector("#pais-provincia").value = String(provincia.pais_id);
      document.querySelector("#titulo-modal-provincia").textContent = "Editar provincia";
      modalProvincia.show();
    } catch (error) {
      mostrarMensaje(error.message, "danger");
    }
  } else if (boton.dataset.accion === "eliminar") {
    if (!confirm("¿Eliminar esta provincia?")) return;
    try {
      await solicitar(`/api/provincias/${id}`, { method: "DELETE" });
      mostrarMensaje("Provincia eliminada correctamente.");
      await seleccionarPais(paisActivoId);
    } catch (error) {
      mostrarMensaje(error.message, "danger");
    }
  }
});

formularioProvincia.addEventListener("submit", async (evento) => {
  evento.preventDefault();
  if (!formularioProvincia.reportValidity()) return;
  const paisId = Number(document.querySelector("#pais-provincia").value);
  const descripcion = document.querySelector("#descripcion-provincia").value;
  try {
    await solicitar(
      provinciaEditandoId ? `/api/provincias/${provinciaEditandoId}` : "/api/provincias",
      {
        method: provinciaEditandoId ? "PUT" : "POST",
        body: JSON.stringify({ pais_id: paisId, descripcion })
      }
    );
    modalProvincia.hide();
    mostrarMensaje(provinciaEditandoId ? "Provincia actualizada correctamente." : "Provincia creada correctamente.");
    paisActivoId = paisId;
    await seleccionarPais(paisActivoId);
  } catch (error) {
    mostrarMensaje(error.message, "danger");
  }
});

cargarPaises().catch((error) => {
  mostrarMensaje(error.message, "danger");
  tablaPaises.innerHTML = '<tr><td colspan="3" class="text-center text-danger py-4">No fue posible cargar los paises.</td></tr>';
});
