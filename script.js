const scents = [
    "Jasmine Bloom: A fresh and floral fragrance.",
    "Warm Amber: A rich and cozy scent for the evening.",
    "Ocean Breeze: A clean and invigorating fragrance for a feeling of calm.",
    "Cedarwood Musk: An earthy and sophisticated aroma."
];

const discoverButton = document.getElementById('discover-button');
const scentRecommendationDiv =document.getElementById('scent-recommendation');

discoverButton.addEventListener('click',()=> {
    const randomIndex =Math.floor(Math.random() * scents.length);
    scentRecommendationDiv.textContent = scents[randomIndex];
});

const addToCartButtons = document.querySelectorAll('.add-to-cart-btn');

addToCartButtons.forEach(button => {
    button.addEventListener('click',() => {
        const productItem = button.parentNode;
        const productName = productItem.querySelector('h3').textContent;
        console.log(`${productName} added to cart`);
    });
});