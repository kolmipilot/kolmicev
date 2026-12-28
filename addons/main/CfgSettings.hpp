class CfgSettings {
    class CBA {
        class Versioning {
            class PREFIX {
                main_addon = QUOTE(ADDON);

                class dependencies {
                    CBA[] = {"cba_main", REQUIRED_CBA_VERSION, "true"};
                    // An older copy of a vehicle mod, loaded beside this one, would take the place of the newer one
                    kolmiabv[] = {"kolmiabv_main", REQUIRED_SOURCE_VERSION, "true"};
                    kolmihercules[] = {"kolmihercules_main", REQUIRED_SOURCE_VERSION, "true"};
                    kolmijab[] = {"kolmijab_main", REQUIRED_SOURCE_VERSION, "true"};
                };
            };
        };
    };
};
