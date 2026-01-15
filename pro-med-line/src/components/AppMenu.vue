<!-- src/components/AppMenu.vue -->
<template>
  <div class="header__bottom">
    <div class="header__bottomq">
      <!-- Home Link -->
      <router-link to="/" class="header-item home-link" active-class="active">
        <svg width="25" height="25" viewBox="0 0 25 25" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
          <rect x="0.499268" y="0.5" width="24" height="24" fill="url(#pattern1_293_1231)" />
          <defs>
            <pattern id="pattern0_293_1231" patternContentUnits="objectBoundingBox" width="1" height="1">
              <use xlink:href="#image0_293_1231" transform="scale(0.0111111)" />
            </pattern>
            <pattern id="pattern1_293_1231" patternContentUnits="objectBoundingBox" width="1" height="1">
              <use xlink:href="#image1_293_1231" transform="scale(0.0111111)" />
            </pattern>           
            <image id="image0_293_1231" width="90" height="90" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFoAAABaCAYAAAA4qEECAAAACXBIWXMAAAsTAAALEwEAmpwYAAADJ0lEQVR4nO2cv0+TURSGr9Goi4mzGicddNPFhKVyTxNx0YlENycnf4yubuKf4GSCTm46ubEY6DkUq+EeiDAYjcqoQmJMNNZcMFKBSqH367n9+j7JWaDQ3qcv9/veXFLnAAAAAABAC5W3EwcpyH0f+BOpLJHKWPxa62NAl1TnZ45Q4BqpNFvHB35ZDfXj3f5+4JwjlTNe+d1GyS2yP57X+jnI6gI/J1coyLd2kltkf/eBr0H2DhltPtkb9+DtBG8SrvygMjGxb6fPN5AMzb84RMpPdyp5XbY8rzQah63XkTWVMHPCq8ztVvL68GJ1duqU9XqypDrLF0j5c/eS/0yQ5eEgl6zXlRUU5Dqp/Egm+e9FUn76wHfcoFNZLSE8nlrw5nTz+HblZjSE/S2F6J/bx3hhjt93fVtClLlwyev7NsfnbPd6OrjLGXNlKyFU0MS0tis3G5O8xSy5fmI41K52UkIKlL1luenkZ12ZSwgVJXxDuSmF6KG1EvLMWu7/yk3fi67q1Mk0JaSoWSs3fS3aq1z0gb/Yy9xWdkdFyeWIV7kdC4O9REk2LidGFhYOkMpDaylUZtHtTkKoJONywM/Vz3rl99YyqMyirUsIlV10biWEyig63ujHG37rxVMPp+cnN/mXECloeNGH2umeSKbAI0lPQrTPJsgy6fTlQiWXsYTQrmTzL1K+65rNPUkFx9MFr/LYfIGa2QR+lPTkxavcM1+U5jnRTTrRa+dm5ouiDCeezEC09kB2kA/JRA9SKSHLrWP1KF5lDFuI2PwbgnWaqMdTuFCIFogmJNr+T52wdYi5NOzRai8UF0MtTgpEa2/SB9EK0VkXFodEC0SXqRk6JFogGokW3EcTtg77/ZiwR0N0EqxTS0g0RCfFOrWEREN0UqxTS0g0RCfFOrWEREN0UqxTS0g0RCfFOrWEREN0UqxTS0i0vWjK4M0biEQTRIu5sD5MNK9YL556ND7IV0vRPECipyxF3xoc0dM3rD/W51XpJas0zD+btPK6dqzMsr1Kw7+ZPOpyYDXZgW/GfawcF0he8UEm43ZhnmQAAAAAAAAAAAAAlx+/Ae2f6uJQSxg0AAAAAElFTkSuQmCC"/>
            <image id="image1_293_1231" width="90" height="90" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFoAAABaCAYAAAA4qEECAAAACXBIWXMAAAsTAAALEwEAmpwYAAAC+klEQVR4nO2csW4TQRiEF4FCmkjUgKiggA4aHgFooIoEHRUVhup8MytLS0d4BCqkwAtAxRMAaQgVTaogSEogSAgJxKELtuRYduI4e/fvneeTponiOPtlvHe/NjrnhBBCCCHEECGERQBPAGyR3Ca5Un5t+HvEEcmy7DTJdySLkbzP8/zcUX++cM7leX6Z5OYYyYN8AXBVso4Aydskf+4jeZBf3vu7kn1IlpeXj5d78BSCR/M0hHDisO83l2RZtkTy5QySdwPgdQjhlPU6kgbAeZIfZ5U8lI1ut3vRej1J4r2/BuBrBMmD7AC4ab2upABwD8DviJIH+QMgd/NOCGGR5GoFgkezetBwE0JYGBqI9tw+9oejBdfUIQTAWg2SBxfJtfI9J/0+U9zlrLgWDiFFRbK3Jg03Y5o8mm3XJADcmXIIqSpjh5tpXutaPoQUFWXPcNMK0VmWLQF4lYDcicNN40X3er0LkYaQqrI73DRatPf+BslvCcg8qNlTDUouRUg+LAcGa4mMGJcSnU7nJIBn1lLYZtH7nIQUbYhLAe/9FQCfrGWwzaITGEKKVotOcAgpWie6vNEvb/itF88aU/vJTQOGkKKibJC8VItkANcjn4QUDctOnue3KpXcxiGEs+UvyUfOuWNRBZenCyRfJLDAIqUAeB715AXAY+tFMdGUbqKJ7p+bmS+KCaY8mZFo1iL6c0zRczOU0HLr6F8MS9naQmjwbwjWbWLNqVyoRFOiqUbbf9SprYPm0rRH016oLoasTopEs572STQlOumBxanRlOg2TYZOjaZEq9HUfTS1ddjvx9QeLdFRsG4t1WiJjop1a6lGS3RUrFtLNVqio2LdWqrREh0V69ZSjZboqFi3lmq0REfFurVUo+1FM4E/3lw0mhJNc2GNazSAH9aLZ00B8N1SdG0PCKS96LeWoh/Mkej7po/1IflhDiSvmz+btNvtnm2zbADr3vszLgX6ze6U+1gbLpD4v4Y35XZh3mQhhBBCCCGEEEIIlx7/AHPIan+R3ZBqAAAAAElFTkSuQmCC"/>
            </defs>
          </svg>
        Главная
      </router-link>

      <router-link  :to="{ name: 'catalog', params: { showCategoriesPopup: true } }"  class="header-item catalog-link" active-class="active">
        <svg width="25" height="25" viewBox="0 0 25 25" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
        <rect x="0.832764" y="0.5" width="24" height="24" fill="url(#pattern0_438_565)"/>
        <defs>
        <pattern id="pattern0_438_565" patternContentUnits="objectBoundingBox" width="1" height="1">
        <use xlink:href="#image0_438_565" transform="scale(0.0111111)"/>
        </pattern>
        <pattern id="pattern1_438_565" patternContentUnits="objectBoundingBox" width="1" height="1">
        <use xlink:href="#image1_438_565" transform="scale(0.0111111)"/>
        </pattern>
        <image id="image0_438_565" width="90" height="90" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFoAAABaCAYAAAA4qEECAAAACXBIWXMAAAsTAAALEwEAmpwYAAACK0lEQVR4nO2cO07EQBBEOwKOwO+IGJL9dDnx7fhEwFEQJERGI5YECWnX4JmiXE/qaB1U1fa27ZZ2IowxxhhjjDHGGGNMDMNwAuAmMx8AvAEYResNwH1mXnddd1z1q99sNpeZ+UwQwli5nor3ap280JDHr7CrdHYZFwRmx8bVzR70biaPS67MvKsR9Gtro2gf9OvsQbc2CZJy0HDQY+sudEejfXAeHWgfqmc0HPSfdE1mvgPYrNfr85/u8uWzzNzurnVHY1rQ230fo8q1DhrTOq3v+7N9g16tVqcOGnVuOA4aDjqUugbE2kLJDIi1hZIZEGsLJTMg1hZKZkCsLZTMgFhbKJkBsbZQMgNibaFkBsTaQskMiLUdzByrzlb8ZsXKGPQ2yJmyYp1d1JyrzlZMWbHOLopOkKovOkGqvugEqfqiE6Tqi06Qqi86Qaq+DhXE+KLynb7vL/590P/hhQVAKgT9XsJm7GypV/DfVAhpCyUzINYWSmZArC2UzIBYWyiZAbG2UDIDYm2hZAbE2kLJDIi1hZIZEGsLJTMg1hZKZkCsLZTMgFhbMJtZH7CImrLqdNA4fMU6ZdXpoLH/itV/6BSvmJvWBkFSDhoOemzdhe5otA/OowMLndE+jg3lsfOlRtA+YDDrHDB43fpni8aVmVezB10OQC0HoS445MdhGI6iBuVo3yWGnZmPZXkVNdl1dlfmlfINMj+93ZZxUa2TjTHGGGOMMcYYY4KbD0lkB5+FdmofAAAAAElFTkSuQmCC"/>
        <image id="image1_438_565" width="90" height="90" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFoAAABaCAYAAAA4qEECAAAACXBIWXMAAAsTAAALEwEAmpwYAAACVUlEQVR4nO2cQU4bQRBFa0V8hCRwF0tdluACuUUwO5zbsXPcA1FA6gLBhjMgs2E1qBNlEymSZ8h0fcr/SbWyF/9/l2vcJblFCCGEEEIIIYQQQojMHy9myboztZyT5We1ro9YqXoreaOWlycPDx+afvTzm82RWnfjHYK2r+vqvU3IjxezPQ25/xN2k87+PS7czfauVfLp5EHXmexu1Hwrle57i6C33kbVvfK2QdDeJjuIYtDGoHvvLmRHm39wHB3mHypntDHo/9I1yfJLss354u7H53895etrqeRVfS872kYGXfJq159R9b0M2sYFfXx79WnXoOclf2TQ1uaBw6CNQUukrlFgbRLJjAJrk0hmFFibRDKjwNokkhkF1iaRzCiwNolkRoG1SSQzCqxNIplRYG0SyYwCaxvMFKtOL96yYsULesCq04sxK9bJRU256vRizIp1clFwgqL6ghMU1RecoKi+4ARF9QUnKKovOEFRfQ0VhHhQ+Zt0vz5890G/hwPLouRvMY7gJa8QOzvUEfwtJYG0SSQzCqxNIplRYG0SyYwCa5NIZhRYm0Qyo8DaJJIZBdYmkcwosDaJZEaBtUkkMwqsTSKZUWBtEsmMAmsTZDOLAYuoMatOBm3DV6xjVp0M2nZfsfIPncFLpsbboIIUgzYG3Xt3ITva/IPj6LC9ndG8ji2V7qlF0LxgsLS5YHDp/bVV50rl8uvkQdcLUOtFqHsbsnU/v5RyIA2vNb7ex5DT/fpQWvKrs0s+rfMq9gMyb1Pp1nVcNOtkQgghhBBCCCGEEMHmFZ30bexBTwJqAAAAAElFTkSuQmCC"/>
        </defs>
        </svg>

        Услуги
      </router-link>

      <router-link to="/promotions" class="header-item promotions-link" active-class="active">
        
        <svg width="25" height="25" viewBox="0 0 25 25" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
          <rect x="0.166016" y="0.5" width="24" height="24" fill="url(#pattern0_438_386)"/>
          
          <defs>
          <pattern id="pattern0_438_386" patternContentUnits="objectBoundingBox" width="1" height="1">
          <use xlink:href="#image0_438_386" transform="scale(0.0111111)"/>
          </pattern>
          <pattern id="pattern1_438_386" patternContentUnits="objectBoundingBox" width="1" height="1">
          <use xlink:href="#image1_438_386" transform="scale(0.0111111)"/>
          </pattern>
          <image id="image0_438_386" width="90" height="90" xlink:href="data:image/png;base64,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"/>
          <image id="image1_438_386" width="90" height="90" xlink:href="data:image/png;base64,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"/>
          </defs>
        </svg>
        
        Акции дня
      </router-link>
     <router-link to="/cart" class="friends-link header-item" active-class="active">
        <div class="red_circle">{{ cartItems.length }}</div>
        <img 
          :src="$route.path === '/cart' ? '/static/img/cart.png' : '/static/img/cart2.png'" 
          class="korzina_main" 
          alt="Cart"
        >
        Мои заказы
      </router-link> 

    </div>
  </div>
</template>

<script>
export default {
  name: 'AppMenu',
  computed: {
    cartItems() {
      return this.$store.getters.cart;
    },
  },
}

</script>

<style scoped>
.home-link.active > svg > rect {
  fill: url(#pattern0_293_1231)
}
.catalog-link.active > svg > rect {
  fill: url(#pattern1_438_565)
}
.promotions-link.active > svg > rect {
  fill: url(#pattern1_438_386)
}
/* .friends-link.active > .korzina_main {
 background: url("/static/img/cart2.png"); 
} */
</style>
