document.addEventListener('DOMContentLoaded', () => {

    // 1. Intersection Observer for Scroll Animations
    const observerOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('appear');
                // Optional: stop observing once it has appeared
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    const animatedElements = document.querySelectorAll('.fade-in, .slide-up');
    animatedElements.forEach(el => observer.observe(el));

    // 2. Video Hover-to-Play Logic
    const videos = document.querySelectorAll('.hover-play');
    
    videos.forEach(video => {
        // Find the closest wrapper to manage hover state
        const wrapper = video.closest('.video-wrapper');
        
        if(wrapper) {
            wrapper.addEventListener('mouseenter', () => {
                video.play().catch(e => console.log("Video play error:", e));
            });
            
            wrapper.addEventListener('mouseleave', () => {
                video.pause();
                // Optional: Reset to start
                // video.currentTime = 0; 
            });
        }
    });

});
