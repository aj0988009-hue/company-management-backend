
const API = "https://company-management-backend-1-jvxu.onrender.com";

async function checkBackend() {
  try {
    const response = await fetch(API);
    if (response.ok) {
      console.log("Backend connected successfully");
    }
  } catch (error) {
    console.log("Backend connection failed");
  }
}

checkBackend();

function openSection(section) {
  alert(section + " Management");
}

console.log("Company Management App Ready");
