<template>
  <div id='Base-Navbar'>
    <!-- nav bar -->
    <nav class="navbar navbar-expand-lg fixed-top bg-body-tertiary" data-bs-theme="light">
      <div class="container">

        <router-link :to="{ name: 'Home' }" class="navbar-brand navbar-brand-sh">
          <img id="navbar-brand-logo-sh" :src=brandLogo alt="Bootstrap">
          <span id="navbar-brand-name-sh"> Schedule.ai </span>
        </router-link>


        <button class="navbar-toggler navbar-toggler-sh" type="button" data-bs-toggle="collapse"
          data-bs-target="#navbarNavDropdown" aria-controls="navbarNavDropdown" aria-expanded="false"
          aria-label="Toggle navigation">
          <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="navbarNavDropdown">
          <div class="navbar-nav navbar-nav-sh">

            <router-link :to="{ name: 'Home' }" class="nav-item nav-item-sh">
              <span class="nav-link nav-link-sh" aria-current="page">
                HOME
              </span>
            </router-link>

            <span class="nav-item nav-item-sh" style="cursor: pointer;" @click="payment_comingSoon_notification()">
              <span class="nav-link nav-link-sh" aria-current="page">
                About Us
              </span>
            </span>

            <span class="nav-item nav-item-sh" style="cursor: pointer;" @click="payment_comingSoon_notification()">
              <span class="nav-link nav-link-sh" aria-current="page">
                Contact
              </span>
            </span>

            <span class="nav-item nav-item-sh" style="cursor: pointer;" @click="payment_comingSoon_notification()">
              <span class="nav-link nav-link-sh" aria-current="page">
                Profile
              </span>
            </span>

            <!-- <router-link :to="{ name: 'About-Us' }" class="nav-item nav-item-sh">
              <span class="nav-link nav-link-sh" aria-current="page">
                About us
              </span>
            </router-link> -->

            <!-- <div @click="signout" v-if="isSignedIn" class="nav-item nav-item-sh" style="cursor: pointer;">
              <span class="nav-link nav-link-sh">
                Sign Out
              </span>
            </div> -->

          </div>
        </div>
      </div>
    </nav>
    <!-- ^ nav bar -->

  </div>
</template>

<script>
import { mapState } from 'vuex'

export default {
  name: "BaseNavbar",

  props: {},

  data() {
    return {
      brandLogo: require('@/assets/logos/Brand-Logo.png'),
    }
  },

  methods: {
    payment_comingSoon_notification(){
      var errorMessage = {
        catergory: 'notification',
        title: 'New Update',
        message: 'This feature will be available soon.'
      }
      this.$store.dispatch('notificationStore/showNotification', errorMessage);
    },
  },

  computed: {
    ...mapState('AuthStore', ['isAuthenticated']),

    isSignedIn(){
      return this.isAuthenticated;
    },
  }
}
</script>

<style scoped lang="scss">

/* ---------- navbar ---------- */
#Base-Navbar nav {
  opacity: 0.95;
  box-shadow: 1px 1px 16px 0px #bdbbbb;

  #navbarNavDropdown {
    justify-content: flex-end;
  }

  .container {
    .show {
      /* this add style to navbar, while navbar is collapsed. */
      margin-bottom: 10px;
    }

    .dropdown .show {
      /* this add style to dropdown, while navbar is collapsed. */
      margin-bottom: 0px;
    }
  }
}


.navbar-brand-sh {
  // color: #002233;
  // text-shadow: 3px 3px 3px rgba(184, 92, 255, 0.3882352941);
  color: #0a2e41;
  text-shadow: 2px 2px 6px #0a2e4163;
  text-decoration: none;
  margin-left: 15px;

  #navbar-brand-logo-sh {
    width: 40px;
    margin-top: -8px;
  }

  #navbar-brand-name-sh {
    font-family: 'Space Grotesk';
    font-size: 1.8rem;
    font-weight: bold;
    // text-shadow: 3px 3px 3px #b85cff63;
  }
}


#Base-Navbar .navbar-toggler-sh {
  margin-right: 15px;
}


#Base-Navbar .navbar-nav-sh {
  align-items: center;
}


#Base-Navbar .navbar-nav {
  .nav-link-sh {
    padding: 6px 15px;
  }

  .nav-item-sh {
    text-decoration: none;
    letter-spacing: 1px;
    text-align: left;
    font-family: 'Poppins';
    font-weight: normal;
  }
}


.router-link-active :nth-child(1) {
  /* style for avtive link in nav */
  // color: #fff !important;
  color: #09004f  !important;
  font-weight: bolder;
}


// from extra-small screen to large-screen
@media only screen and (max-width: 960px) {
  
  #Base-Navbar {
    .navbar .navbar-nav-sh {
      align-items: start;
    }
  }

}

/* ---------- ^ navbar ---------- */

</style>