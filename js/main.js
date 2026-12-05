(function(){
  var root=document.documentElement,key='fintrack-theme';
  var saved=null;try{saved=localStorage.getItem(key)}catch(e){}
  
  root.setAttribute('data-theme',saved||'dark');
  document.addEventListener('DOMContentLoaded',function(){
    var t=document.getElementById('theme-toggle');
    if(t){t.addEventListener('click',function(){var n=root.getAttribute('data-theme')==='dark'?'light':'dark';root.setAttribute('data-theme',n);try{localStorage.setItem(key,n)}catch(e){}t.setAttribute('aria-pressed',String(n==='light'))})}
    var m=document.getElementById('menu-btn'),l=document.getElementById('nav-list');
    if(m&&l){m.addEventListener('click',function(){var o=l.classList.toggle('open');m.setAttribute('aria-expanded',String(o))})}
    var y=document.getElementById('year');if(y)y.textContent=new Date().getFullYear();
    var els=document.querySelectorAll('.reveal');
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});els.forEach(function(e){io.observe(e)})}else{els.forEach(function(e){e.classList.add('in')})}
  });
})();
