const clinicsList = document.getElementById('clinics-list');
const usersList = document.getElementById('users-list');
const servicesList = document.getElementById('services-list');
const messageArea = document.getElementById('message-area');

const showMessage = (message) => {
  messageArea.textContent = message;
};

const renderList = (items, mapper) => items.map(mapper).join('');

const clinicCard = (clinic) => `
  <div class="card">
    <p><strong>ID:</strong> ${clinic.id}</p>
    <p><strong>Name:</strong> ${clinic.clinic_name}</p>
    <p><strong>Address:</strong> ${clinic.address}</p>
    <p><strong>District:</strong> ${clinic.district}</p>
    <p><strong>Phone:</strong> ${clinic.phone_number}</p>
  </div>
`;

const userCard = (user) => `
  <div class="card">
    <p><strong>ID:</strong> ${user.id}</p>
    <p><strong>Username:</strong> ${user.username}</p>
    <p><strong>Email:</strong> ${user.email}</p>
  </div>
`;

const serviceCard = (service) => `
  <div class="card">
    <p><strong>ID:</strong> ${service.id}</p>
    <p><strong>Service:</strong> ${service.service_name}</p>
    <p><strong>Description:</strong> ${service.description}</p>
    <p><strong>Clinic ID:</strong> ${service.clinic_id}</p>
  </div>
`;

const fetchClinics = async () => {
  const response = await fetch('/clinics');
  const clinics = await response.json();
  clinicsList.innerHTML = renderList(clinics, clinicCard);
};

const fetchUsers = async () => {
  const response = await fetch('/users');
  const users = await response.json();
  usersList.innerHTML = renderList(users, userCard);
};

const fetchServices = async () => {
  const response = await fetch('/services');
  const services = await response.json();
  servicesList.innerHTML = renderList(services, serviceCard);
};

const postData = async (url, data) => {
  const response = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });
  return response.json();
};

const putData = async (url, data) => {
  const response = await fetch(url, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });
  return response.json();
};

const deleteData = async (url) => {
  const response = await fetch(url, {
    method: 'DELETE'
  });
  return response.json();
};

const getClinicForm = document.getElementById('get-clinic-form');
getClinicForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const id = event.target.id.value;
  const response = await fetch(`/clinics/${id}`);
  const clinic = await response.json();
  if (!clinic || !clinic.id) {
    showMessage(`Clinic with ID ${id} not found.`);
    return;
  }
  clinicsList.innerHTML = clinicCard(clinic);
  showMessage(`Fetched clinic ID ${id}`);
});

const updateClinicForm = document.getElementById('update-clinic-form');
updateClinicForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const id = event.target.id.value;
  const data = {
    clinic_name: event.target.clinic_name.value,
    address: event.target.address.value,
    district: event.target.district.value,
    phone_number: event.target.phone_number.value
  };
  const result = await putData(`/clinics/${id}`, data);
  showMessage(JSON.stringify(result, null, 2));
  fetchClinics();
});

const deleteClinicForm = document.getElementById('delete-clinic-form');
deleteClinicForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const id = event.target.id.value;
  const result = await deleteData(`/clinics/${id}`);
  showMessage(JSON.stringify(result, null, 2));
  fetchClinics();
});

const clinicForm = document.getElementById('clinic-form');
clinicForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = {
    clinic_name: event.target.clinic_name.value,
    address: event.target.address.value,
    district: event.target.district.value,
    phone_number: event.target.phone_number.value
  };
  const result = await postData('/clinics', data);
  showMessage(JSON.stringify(result, null, 2));
  clinicForm.reset();
  fetchClinics();
});

const searchForm = document.getElementById('search-form');
searchForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const district = event.target.district.value;
  if (!district) {
    showMessage('Please enter a district to search.');
    return;
  }
  const response = await fetch(`/clinics/search/${encodeURIComponent(district)}`);
  const result = await response.json();
  clinicsList.innerHTML = renderList(result, clinicCard);
  showMessage(`Found ${result.length} clinic(s) in ${district}`);
});

const refreshClinicsButton = document.getElementById('refresh-clinics');
refreshClinicsButton.addEventListener('click', fetchClinics);

const userForm = document.getElementById('user-form');
userForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = {
    username: event.target.username.value,
    email: event.target.email.value,
    password: event.target.password.value
  };
  const result = await postData('/users', data);
  showMessage(JSON.stringify(result, null, 2));
  userForm.reset();
  fetchUsers();
});

const refreshUsersButton = document.getElementById('refresh-users');
refreshUsersButton.addEventListener('click', fetchUsers);

const serviceForm = document.getElementById('service-form');
serviceForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = {
    service_name: event.target.service_name.value,
    description: event.target.description.value,
    clinic_id: Number(event.target.clinic_id.value)
  };
  const result = await postData('/services', data);
  showMessage(JSON.stringify(result, null, 2));
  serviceForm.reset();
  fetchServices();
});

const refreshServicesButton = document.getElementById('refresh-services');
refreshServicesButton.addEventListener('click', fetchServices);

fetchClinics();
fetchUsers();
fetchServices();

