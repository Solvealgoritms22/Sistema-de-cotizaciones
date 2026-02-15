let currentItems = [];
let allProducts = [];

// Formateador de moneda (Punto para miles, Coma para decimales)
const formatCurrency = (amount) => {
    return new Intl.NumberFormat('es-ES', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(amount);
};

// Navegación
function showView(viewId) {
    document.querySelectorAll('.view').forEach(v => v.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));

    document.getElementById(`view-${viewId}`).classList.add('active');
    event?.target?.classList?.add('active');

    // Cargar datos según la vista
    if (viewId === 'dashboard') loadCotizaciones();
    if (viewId === 'clientes') loadClientes();
    if (viewId === 'productos') loadProductos();
    if (viewId === 'nueva-cotizacion') prepareWizard();

    // Reinicializar iconos si es necesario
    lucide.createIcons();
}

// Imprimir
async function imprimirCotizacion(id) {
    const res = await fetch(`/api/cotizaciones/${id}`);
    if (!res.ok) {
        showToast("Error al obtener detalles de la cotización");
        return;
    }
    const cot = await res.json();

    // Poblar plantilla de impresión
    document.getElementById('pr-nro').innerText = cot.id;
    document.getElementById('pr-fecha').innerText = new Date(cot.fecha).toLocaleDateString();
    document.getElementById('pr-cli-nombre').innerText = cot.cliente.nombre;
    document.getElementById('pr-cli-contacto').innerText = `${cot.cliente.correo} | ${cot.cliente.telefono}`;

    const tbody = document.getElementById('pr-items');
    tbody.innerHTML = '';
    let subtotal = 0;

    cot.items.forEach(item => {
        subtotal += item.subtotal;
        tbody.innerHTML += `
            <tr>
                <td>${item.producto}</td>
                <td class="text-right">${item.cantidad}</td>
                <td class="text-right">$${formatCurrency(item.precio)}</td>
                <td class="text-right">$${formatCurrency(item.subtotal)}</td>
            </tr>
        `;
    });

    const iva = subtotal * 0.15;
    document.getElementById('pr-subtotal').innerText = `$${formatCurrency(subtotal)}`;
    document.getElementById('pr-iva').innerText = `$${formatCurrency(iva)}`;
    document.getElementById('pr-total').innerText = `$${formatCurrency(cot.total)}`;

    // Pequeño delay para asegurar que el DOM se actualizó antes de imprimir
    setTimeout(() => {
        window.print();
    }, 250);
}

// Eliminar
async function eliminarCotizacion(id) {
    if (!confirm("¿Estás seguro de eliminar esta cotización?")) return;
    const res = await fetch(`/api/cotizaciones/${id}`, { method: 'DELETE' });
    if (res.ok) {
        showToast("Cotización eliminada");
        loadCotizaciones();
    }
}

// Auxiliares
function showToast(msg) {
    const t = document.getElementById('toast');
    t.innerText = msg;
    t.classList.add('show');
    setTimeout(() => t.classList.remove('show'), 3000);
}

// --- Carga de Datos ---

async function loadCotizaciones() {
    const res = await fetch('/api/cotizaciones');
    const data = await res.json();
    const tbody = document.querySelector('#table-cotizaciones tbody');
    tbody.innerHTML = '';

    if (data.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="5" class="empty-state">
                    <i data-lucide="file-x-2"></i>
                    <p>No hay cotizaciones registradas</p>
                </td>
            </tr>
        `;
    } else {
        data.forEach(c => {
            tbody.innerHTML += `
                <tr>
                    <td>#${c.id}</td>
                    <td>${c.cliente}</td>
                    <td>${new Date(c.fecha).toLocaleDateString()}</td>
                    <td><strong style="color: #818cf8">$${formatCurrency(c.total)}</strong></td>
                    <td class="actions-cell">
                        <button onclick="imprimirCotizacion(${c.id})" class="action-btn print" title="Imprimir"><i data-lucide="printer"></i></button>
                        <button onclick="eliminarCotizacion(${c.id})" class="action-btn delete" title="Eliminar"><i data-lucide="trash-2"></i></button>
                    </td>
                </tr>
            `;
        });
    }
    lucide.createIcons();
    updateStats(data);
}

function updateStats(data) {
    const total = data.reduce((acc, c) => acc + c.total, 0);
    document.getElementById('stats-content').innerHTML = `
        <div style="font-size: 1.5rem; margin-top: 1rem;">$${formatCurrency(total)}</div>
        <p style="color: var(--text-muted); font-size: 0.8rem;">Facturado en ${data.length} cotizaciones</p>
    `;
}

async function loadClientes() {
    const res = await fetch('/api/clientes');
    const data = await res.json();
    const list = document.getElementById('list-clientes');
    list.innerHTML = '';
    data.forEach(c => {
        list.innerHTML += `
            <div class="data-item">
                <div>
                    <strong>${c.nombre}</strong><br>
                    <small>${c.correo} | ${c.telefono}</small>
                </div>
            </div>
        `;
    });
}

async function loadProductos() {
    const res = await fetch('/api/productos');
    const data = await res.json();
    allProducts = data;
    const list = document.getElementById('list-productos');
    list.innerHTML = '';
    data.forEach(p => {
        list.innerHTML += `
            <div class="data-item">
                <div>
                    <strong>${p.nombre}</strong><br>
                    <small>${p.descripcion}</small>
                </div>
                <strong>$${formatCurrency(p.precio)}</strong>
            </div>
        `;
    });
}

// --- Formularios ---

document.getElementById('form-cliente').onsubmit = async (e) => {
    e.preventDefault();
    const payload = {
        nombre: document.getElementById('cli-nombre').value,
        correo: document.getElementById('cli-correo').value,
        telefono: document.getElementById('cli-tel').value
    };
    await fetch('/api/clientes', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    });
    e.target.reset();
    showToast("Cliente registrado correctamente");
    loadClientes();
};

document.getElementById('form-producto').onsubmit = async (e) => {
    e.preventDefault();
    const payload = {
        nombre: document.getElementById('prod-nombre').value,
        descripcion: document.getElementById('prod-desc').value,
        precio: document.getElementById('prod-precio').value
    };
    await fetch('/api/productos', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    });
    e.target.reset();
    showToast("Producto añadido al catálogo");
    loadProductos();
};

// --- Wizard de Cotización ---

async function prepareWizard() {
    currentItems = [];
    renderTempTable();

    // Poblar selects
    const resCli = await fetch('/api/clientes');
    const clis = await resCli.json();
    const cliSel = document.getElementById('cot-cliente-sel');
    cliSel.innerHTML = '<option value="">Seleccione un cliente...</option>';
    clis.forEach(c => cliSel.innerHTML += `<option value="${c.id}">${c.nombre}</option>`);

    const resProd = await fetch('/api/productos');
    allProducts = await resProd.json();
    const prodSel = document.getElementById('cot-producto-sel');
    prodSel.innerHTML = '<option value="">Seleccione producto...</option>';
    allProducts.forEach(p => prodSel.innerHTML += `<option value="${p.id}">${p.nombre} ($${p.precio})</option>`);
}

function addItem() {
    const pId = document.getElementById('cot-producto-sel').value;
    const cant = parseInt(document.getElementById('cot-cantidad').value);

    if (!pId || cant <= 0) return;

    const prod = allProducts.find(p => p.id == pId);
    currentItems.push({ ...prod, cantidad: cant });
    renderTempTable();
}

function renderTempTable() {
    const tbody = document.querySelector('#table-items-temp tbody');
    tbody.innerHTML = '';
    let subtotal = 0;

    currentItems.forEach((item, idx) => {
        const lineVal = item.precio * item.cantidad;
        subtotal += lineVal;
        tbody.innerHTML += `
            <tr>
                <td>${item.nombre}</td>
                <td>${item.cantidad}</td>
                <td>$${formatCurrency(lineVal)}</td>
                <td><button onclick="removeItem(${idx})" style="background:none; border:none; color:#ef4444; cursor:pointer">X</button></td>
            </tr>
        `;
    });
    const total = subtotal * 1.15; // IVA
    document.getElementById('cot-total-temp').innerText = `$${formatCurrency(total)}`;
}

function removeItem(idx) {
    currentItems.splice(idx, 1);
    renderTempTable();
}

async function finalizarCotizacion() {
    const cId = document.getElementById('cot-cliente-sel').value;
    if (!cId || currentItems.length === 0) {
        alert("Seleccione cliente y añada productos");
        return;
    }

    const payload = {
        cliente_id: cId,
        items: currentItems
    };

    const res = await fetch('/api/cotizaciones', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    });

    if (res.ok) {
        showToast("¡Cotización guardada con éxito!");
        showView('dashboard');
    }
}

// Inicio
window.onload = () => loadCotizaciones();
