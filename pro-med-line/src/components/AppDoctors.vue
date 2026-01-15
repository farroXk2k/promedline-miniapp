<template>
    <div class="categories">
        <div class="pop-up-bar">
            <p>Категории</p>
            <button @click="$emit('close')"><img src="/static/img/cross.svg"></button>
        </div>
        <div class="list-doctors">
            <router-link
              v-for="(doctor, index) in doctorsList"
              :key="index"
              :to="{ name: 'catalog', params: { doctor: index.toString() }}"
              class="item-categorie"
              @click="handleCategorySelect(index)"
            >
            <div class="anketa8" data-v-b51266c0="">
              <img class="doctor_Uliya" :src="doctor.avatar"
              data-v-b51266c0=""><div class="name" data-v-b51266c0="">
              <p class="fullname2" data-v-b51266c0="">{{ doctor.name }} </p>
              <img class="check_mark" src="/static/img/check_mark.svg" data-v-b51266c0="">
            </div>
            <p class="prof2" data-v-b51266c0="">{{ doctor.speciality }}</p>
            <div class="stagh" data-v-b51266c0="">
              <p class="lets2" data-v-b51266c0="">Стаж: <span class="span__let" data-v-b51266c0="">{{ doctor.exp }}</span></p>
            </div>
          </div>
            </router-link>
        </div>
    </div>
</template>

<script>


export default {
  name: 'AppDoctors',
  data() {
    return {
      doctorsList: [
        { exp: " 26 лет", speciality: 'Врач-терапевт', avatar: 'https://i.1.creatium.io/disk2/d7/8b/7e/59418d2e7e934bb9af635031abeb0cadf6/180x192q8/55555555_no_bg_preview_carve_photos.png', name: 'Танукина Юлия', price: "стаж 3к рублей" },
        { exp: " 14 лет", speciality: 'Врач-хирург', avatar: 'https://i.1.creatium.io/disk2/bd/cd/3c/833fcf214f07503e121351e93a8bb3274b/228x180q8/young_man_doctor_wearing_white_coat_stethoscope_lo_no_bg_pre.png', name: 'Шишков Михаил' },
        { exp: " 13 лет", speciality: 'Врач-онколог', avatar: 'https://i.1.creatium.io/disk2/10/c6/3b/e353080f84fdd3da8c6b59f7ee4aaf847f/288x180q8/portrait_young_doctor_holding_clipboard_23_2148352_no_bg_pre.png', name: 'Савницкий Роман' },
        { exp: " 11 лет", speciality: 'Врач-кардиолог', avatar: 'https://i.1.creatium.io/disk2/70/62/fe/f04e244e5ecdd21e74832e38ef67ccc0af/268x180q8/young_bearded_male_doctor_wearing_white_coat_with_no_bg_prev.png', name: 'Ахметов Рустам' },
        { exp: " 18 лет", speciality: 'Врач-невролог', avatar: 'https://i.1.creatium.io/disk2/2f/85/a1/6e0ca11fa139bfb12396514672804bfbb5/227x180q8/front_view_female_physician_with_stethoscope_posin_no_bg_pre.png', name: 'Бекшина Тамара' },
        { exp: " 23 года", speciality: 'Врач-уролог', avatar: 'https://i.1.creatium.io/disk2/4d/03/48/d949fe6648177a6dcbf6734ab0970ca122/180x201q8/snapedit_1727861940481_no_bg_preview_carve_photos.png', name: 'Фоменко Александр' },
        { exp: " 12 лет", speciality: 'Врач-педиатр', avatar: 'https://i.1.creatium.io/disk2/6b/b1/d8/7691ebdaf695d59e09a83718839eaff26d/211x180q8/pretty_woman_medic_hall1_no_bg_preview_carve_photos.png', name: 'Кирикова Анна' },
        { exp: " 10 лет", speciality: 'Врач-нарколог', avatar: 'https://i.1.creatium.io/disk2/b1/ee/e5/881bab95b1b10c4a0f3451d6b2caf051d2/218x180q8/male_doctor_posing_front_white_bricks_wall_no_bg_preview_car.png', name: 'Куц Евгений' },
        { exp: " 24 года", speciality: 'Врач-инфекционист', avatar: 'https://i.1.creatium.io/disk2/ee/35/94/3ced9ab14ce1d6b85f3b4aa854931d3be3/180x198q8/whatsapp_image_2024_09_27_at_15_38_44_no_bg_preview_carve_ph.png', name: 'Таргаков Вадим' },
        { exp: " 10 лет", speciality: 'Врач-реабилитолог', avatar: 'https://i.1.creatium.io/disk2/bb/5a/44/6c431842bacc3130f4620504272a61c8b7/185x180q8/whatsapp_image_2024_09_28_at_02_20_45_no_bg_preview_carve_ph.png', name: 'Ачилов Алишер' },
        { exp: " 16 лет", speciality: 'Медсестра', avatar: 'https://i.1.creatium.io/disk2/91/1a/07/d17aec414afaafb710c345c54144f8bff3/180x202q8/pleased_adult_female_doctor_medical_robe_with_stet_no_bg_pre.png', name: 'Гурина Наталья' },
        { exp: " 10 лет", speciality: 'Медсестра', avatar: 'https://i.1.creatium.io/disk2/ba/e4/82/34c7db0b568ceca94a27ea325a1396659f/193x180q8/portrait_doctor_no_bg_preview_carve_photos.png', name: 'Акимова Наталья' },
        { exp: " 37 лет", speciality: 'Медсестра', avatar: 'https://i.1.creatium.io/disk2/4d/28/64/083c3f34764fe504ab3019bdd12061e6f5/180x180q8/smiley_elder_covid_recovery_center_female_doctor3_no_bg_prev.png', name: 'Варий Татьяна' },
        { exp: " 10 лет", speciality: 'Медсестра', avatar: 'https://i.1.creatium.io/disk2/9a/a0/8e/170560c8c91165b392a629e717007644f4/180x192q8/medium_shot_doctor_holding_x_rays1_no_bg_preview_carve_photo.png', name: 'Любина Виктория' },
      ]
    }
  },
  methods: {
    handleCategorySelect() {
      this.$emit('close')
    }
  }
}
</script>


<style scoped>
/* Add your styles here */

.screen{
    z-index: 100;
    margin-left: 2vh;
    margin-bottom: 15vh;
}
</style>
