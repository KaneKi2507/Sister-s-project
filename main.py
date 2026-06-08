from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivy.lang import Builder
from kivy.core.window import Window

# Simulating mobile screen size for desktop testing
Window.size = (360, 750) 

KV = '''
MDScreen:
    MDBoxLayout:
        orientation: 'vertical'
        padding: "20dp"
        spacing: "10dp"

        # The Environment Image
        Image:
            id: planet_image
            source: 'balanced_earth.png'
            size_hint: (1, 0.3)
            allow_stretch: True
            keep_ratio: True

        # Status Title
        MDLabel:
            id: status_label
            text: "Perfect Harmony"
            halign: "center"
            font_style: "H5"
            size_hint_y: 0.1
            theme_text_color: "Custom"
            text_color: 0, 0.5, 0, 1  # Green color

        # Educational Description Panel
        MDLabel:
            id: desc_label
            markup: True  # Allows bolding with [b] tags
            text: "[b]Ecosystem Thriving[/b]\\n\\n[b]Causes:[/b] Sustainable living, low carbon emissions, and protected forests.\\n\\n[b]Effects:[/b] High biodiversity, clean air, and stable global temperatures.\\n\\n[b]Solutions:[/b] Continue supporting renewable energy and recycling."
            halign: "center"
            valign: "top"
            font_style: "Body2"
            size_hint_y: 0.25
            theme_text_color: "Secondary"

        # --- The 5 Element Sliders (Fixed in place) ---
        MDBoxLayout:
            orientation: 'vertical'
            size_hint_y: 0.35
            spacing: "1dp" 

            MDLabel:
                text: "Earth (Forests, Soil)"
                halign: "center"
                font_style: "Caption"
            Slider:
                id: slider_earth
                min: 0
                max: 100
                value: 50
                on_value: app.check_balance()

            MDLabel:
                text: "Water (Oceans, Rivers)"
                halign: "center"
                font_style: "Caption"
            Slider:
                id: slider_water
                min: 0
                max: 100
                value: 50
                on_value: app.check_balance()

            MDLabel:
                text: "Fire (Heat, Energy)"
                halign: "center"
                font_style: "Caption"
            Slider:
                id: slider_fire
                min: 0
                max: 100
                value: 50
                on_value: app.check_balance()

            MDLabel:
                text: "Air (Atmosphere, Wind)"
                halign: "center"
                font_style: "Caption"
            Slider:
                id: slider_air
                min: 0
                max: 100
                value: 50
                on_value: app.check_balance()

            MDLabel:
                text: "Space (Ozone, Orbit)"
                halign: "center"
                font_style: "Caption"
            Slider:
                id: slider_space
                min: 0
                max: 100
                value: 50
                on_value: app.check_balance()
'''

class EcoSliderApp(MDApp):
    def build(self):
        # Sets the overall color theme
        self.theme_cls.primary_palette = "Teal" 
        return Builder.load_string(KV)

    # Added *args to catch any event data passed by the standard Slider
    def check_balance(self, *args):
        # 1. Get current values from all sliders
        earth = self.root.ids.slider_earth.value
        water = self.root.ids.slider_water.value
        fire = self.root.ids.slider_fire.value
        air = self.root.ids.slider_air.value
        space = self.root.ids.slider_space.value

        # Optional: Print to terminal to verify it's working
        # print(f"Values -> Fire: {fire:.1f} | Water: {water:.1f} | Earth: {earth:.1f}")

        # 2. Update logic and educational text sequentially and distinctly

        # FIRE EXTREMES
        # Overheating (High Fire)
        if fire > 80:
            self.root.ids.planet_image.source = 'fire_earth.jpg' # Use jpg
            self.root.ids.status_label.text = "Warning: Overheating!"
            self.root.ids.status_label.text_color = (0.8, 0, 0, 1) # Red
            self.root.ids.desc_label.text = "[b]Global Warming[/b]\n\n[b]Causes:[/b] Burning fossil fuels traps greenhouse gases in our atmosphere.\n\n[b]Effects:[/b] Melting ice caps, severe wildfires, and desertification of farm lands.\n\n[b]Solutions:[/b] Transition to solar/wind energy and reduce personal carbon footprints."

        # Freezing (Low Fire)
        elif fire < 20:
            self.root.ids.planet_image.source = 'frozen_earth.jpg' # Use jpg
            self.root.ids.status_label.text = "Warning: Freezing!"
            self.root.ids.status_label.text_color = (0, 0, 0.8, 1) # Blue
            self.root.ids.desc_label.text = "[b]Extreme Freezing[/b]\n\n[b]Causes:[/b] Severe atmospheric blocking and disrupted ocean currents blocking heat.\n\n[b]Effects:[/b] Widespread crop failure, frozen waterways, and threat to wildlife survival.\n\n[b]Solutions:[/b] Regulate global emissions to stabilize the climate and protect ocean currents."

        # WATER EXTREMES
        # Flooding (High Water)
        elif water > 80:
            self.root.ids.planet_image.source = 'water_earth.png' # Use png
            self.root.ids.status_label.text = "Warning: Flooding!"
            self.root.ids.status_label.text_color = (0, 0, 0.8, 1) # Blue
            self.root.ids.desc_label.text = "[b]Severe Flooding[/b]\n\n[b]Causes:[/b] Rising sea levels from melted glaciers and extreme, unnatural storm systems.\n\n[b]Effects:[/b] Destruction of homes, contamination of drinking water, and loss of life.\n\n[b]Solutions:[/b] Build green infrastructure to absorb rain and protect coastal wetlands."

        # Drought (Low Water)
        elif water < 20:
            self.root.ids.planet_image.source = 'drought_earth.jpg' # Use jpg
            self.root.ids.status_label.text = "Warning: Drought!"
            self.root.ids.status_label.text_color = (0.6, 0.3, 0, 1) # Brown
            self.root.ids.desc_label.text = "[b]Water Scarcity[/b]\n\n[b]Causes:[/b] Climate change altering rain patterns and over-extraction of groundwater.\n\n[b]Effects:[/b] Cracked dry earth, massive crop failures, and severe famine.\n\n[b]Solutions:[/b] Implement strict water conservation, rainwater harvesting, and fix leaks."

        # EARTH EXTREMES
        # Deforestation (Low Earth)
        elif earth < 20:
            self.root.ids.planet_image.source = 'barren_earth.jpg' # Use jpg
            self.root.ids.status_label.text = "Warning: Deforestation!"
            self.root.ids.status_label.text_color = (0.6, 0.3, 0, 1) # Brown
            self.root.ids.desc_label.text = "[b]Deforestation[/b]\n\n[b]Causes:[/b] Mass logging and clearing massive forests for unsustainable agriculture.\n\n[b]Effects:[/b] Extreme soil erosion, massive biodiversity loss, and higher carbon in the air.\n\n[b]Solutions:[/b] Plant new trees, support sustainable farming, and stop illegal logging."

        # Ecological Abundance (NEW High Earth state) - Pointing to NEW image
        elif earth > 80:
            self.root.ids.planet_image.source = 'abundant_earth.png' # Use png
            self.root.ids.status_label.text = "Ecological Abundance!"
            self.root.ids.status_label.text_color = (0.3, 0.8, 0.3, 1) # Bright Green
            self.root.ids.desc_label.text = "[b]Thriving Planet[/b]\n\n[b]Causes:[/b] Mass reforestation, regenerative agriculture, and protected wildlife corridors.\n\n[b]Effects:[/b] Increased biodiversity, efficient carbon filtering, stable and resilient ecosystems, and enhanced natural beauty.\n\n[b]Solutions:[/b] Implement sustainable land use policies, promote agroforestry, and support global tree-planting initiatives."

        # AIR/SPACE EXTREMES - All trigger smog logic
        elif air > 80 or air < 20 or space > 80 or space < 20:
            self.root.ids.planet_image.source = 'air_earth.png' # Use png
            self.root.ids.status_label.text = "Warning: Heavy Smog!"
            self.root.ids.status_label.text_color = (0.4, 0.4, 0.4, 1) # Grey
            self.root.ids.desc_label.text = "[b]Air Pollution[/b]\n\n[b]Causes:[/b] Industrial factory emissions, vehicle exhaust, and chemical pollution.\n\n[b]Effects:[/b] Toxic smog, acid rain, and severe respiratory diseases (like asthma).\n\n[b]Solutions:[/b] Switch to electric vehicles, use public transit, and enforce factory filters."

        # HARMONY STATE
        # Otherwise, everything is in harmony
        else:
            self.root.ids.planet_image.source = 'balanced_earth.png' # Use png
            self.root.ids.status_label.text = "Perfect Harmony"
            self.root.ids.status_label.text_color = (0, 0.5, 0, 1) # Green
            self.root.ids.desc_label.text = "[b]Ecosystem Thriving[/b]\n\n[b]Causes:[/b] Sustainable living, low carbon emissions, and protected forests.\n\n[b]Effects:[/b] High biodiversity, clean air, and stable global temperatures.\n\n[b]Solutions:[/b] Continue supporting renewable energy and recycling."

if __name__ == '__main__':
    EcoSliderApp().run()