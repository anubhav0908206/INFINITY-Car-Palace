const profileIcon = document.getElementById('profileIcon');
const profileBox = document.getElementById('profileBox');

profileIcon.addEventListener('click', () => {
  // Toggle visibility
  profileBox.style.display = profileBox.style.display === 'block' ? 'none' : 'block';
});

// Optional: close the box when clicking outside
document.addEventListener('click', (event) => {
  if (!profileBox.contains(event.target) && !profileIcon.contains(event.target)) {
    profileBox.style.display = 'none';
  }
});
