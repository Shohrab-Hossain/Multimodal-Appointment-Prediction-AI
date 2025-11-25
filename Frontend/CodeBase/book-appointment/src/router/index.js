import { createRouter, createWebHistory } from 'vue-router'

import store from '@/store'; // Import your Vuex store



//  Changing the title of the website
document.title = 'Schedule.ai'



//  defining the route
const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/HomeView.vue'),
    props: true,
    meta: {
      requiresAuth: false, // custom property for authentication
    }
  },
  {
    path: '/prediction',
    name: 'Prediction',
    component: () => import('../views/PredictionView.vue'),
    props: true,
    meta: {
      requiresAuth: false, // custom property for authentication
    }
  },
  {
    path: '/404',
    name: '404',
    component: () => import('../views/404.vue'),
    props: true,
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: { name: '404' }
  }
]


//  Creating route
const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})


// // navigation guard
// router.beforeEach(async (to, from, next) => {
//   // checking the system is already checked for the authenticaiton or not
//   let isAuthChecked = store.state.AuthStore.isAuthChecked;
//   if(!isAuthChecked) await AuthServices.checkUserIsAuthenticated();

//   if (to.meta.requiresAuth) {
//     // checking the user is authenticated or not
//     let isUserAuthenticated = store.state.AuthStore.isAuthenticated;
//     isUserAuthenticated ? next() : next({name: 'Auth'});
    
//   } else {
//     // no guard is required here
//     next();
//   }  
// })


// Exporting the route
export default router
